#
# spec file for package python-deltachat_rpc_client
#
# Copyright (c) 2026 SUSE LLC
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#
# Run the online test suite against a local madmail chatmail relay.
# socket_wrapper lets it use the standard mail ports without root and
# nss_wrapper makes the relay domain resolvable.
%bcond_without relay_tests

Name:           python-deltachat_rpc_client
Version:        2.69.0
Release:        0
Summary:        DeltaChat JSON-RPC client python module
License:        MPL-2.0
URL:            https://github.com/chatmail/core/tree/main/deltachat-rpc-server
Source0:        https://codeload.github.com/chatmail/core/tar.gz/refs/tags/v%{version}#/core-%{version}.tar.gz
# PATCH-FIX-OPENSUSE iroh backup transfer does not work with socket_wrapper
Patch0:         python-deltachat_rpc_client-clone-via-backup-file.patch
BuildRequires:  python-rpm-macros
BuildRequires:  %{python_module base >= 3.8}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module pytest-timeout}
BuildRequires:  %{python_module pytest-xdist}
BuildRequires:  %{python_module imap_tools}
BuildRequires:  %{python_module sqlite3}
BuildRequires:  fdupes
BuildRequires:  deltachat-rpc-server = %{version}
%if %{with relay_tests}
BuildRequires:  madmail
BuildRequires:  nss_wrapper
BuildRequires:  socket_wrapper
%endif
Requires:       deltachat-rpc-server = %{version}
BuildArch:      noarch
%python_subpackages

%description
Python client for the deltachat rpc server.

%prep
%autosetup -p1 -n core-%{version}

%build
cd deltachat-rpc-client/
%pyproject_wheel

%install
cd deltachat-rpc-client/
%pyproject_install
%{python_expand %fdupes %{buildroot}%{$python_sitelib}}

%check
cd deltachat-rpc-client/
%if %{with relay_tests}
relay="$PWD/../madmail-relay"
mkdir -p "$relay/run"
madmail install --local --non-interactive \
  --domain _chatmail.test --hostname _chatmail.test --ip 127.0.0.10 \
  --config-dir "$relay/etc" --state-dir "$relay/state" \
  --tls-mode self_signed --no-obtain-certificate \
  --enable-chatmail --skip-systemd --skip-user
sed -i \
  -e 's#0\.0\.0\.0:#127.0.0.10:#g' \
  -e "s#^runtime_dir .*#runtime_dir $relay/run#" \
  -e 's#^log off#log stderr#' \
  "$relay/etc/madmail.conf"
# Domains starting with "_" make core accept the self-signed certificate
echo '127.0.0.10 _chatmail.test' > "$relay/hosts"
export NSS_WRAPPER_HOSTS="$relay/hosts"
# Unix socket paths are limited in length, so keep the directory short
export SOCKET_WRAPPER_DIR=$(mktemp -d /tmp/swrap.XXXXXX)
export SOCKET_WRAPPER_DEFAULT_IFACE=10
# The default MTU of 1500 splits reads, which stalls tokio's edge-triggered IO
export SOCKET_WRAPPER_MTU=32768
# No path: %%{_libdir} is /usr/lib in noarch packages, let ld.so find them
export LD_PRELOAD=libsocket_wrapper.so:libnss_wrapper.so
madmail --config "$relay/etc/madmail.conf" run --libexec "$relay/state" > "$relay/madmail.log" 2>&1 &
trap "kill $!; rm -f %{buildroot}/test-data" EXIT
timeout 10 bash -c 'until : 3<>/dev/tcp/_chatmail.test/993; do sleep 0.2; done' 2>/dev/null || exit 1
# The pytest plugin looks for test-data/ in the parents of its installed location
ln -s "$PWD/../test-data" %{buildroot}/test-data
export CHATMAIL_DOMAIN=_chatmail.test
# test_cross_core.py installs older core versions from PyPI
ignore="--ignore tests/test_cross_core.py"
# direct_imap needs IMAP features madmail lacks (UID SEARCH, MOVE of fresh messages)
donttest="test_markseen_message_and_mdn or test_moved_markseen or test_trash_multiple_messages"
donttest="$donttest or test_one_account_send_bcc_setting or test_background_fetch_from_second_transport"
donttest="$donttest or test_background_fetch_no_duplicates or test_delete_available_msg"
donttest="$donttest or test_delete_fully_downloaded_msg or test_dont_move_sync_msgs"
donttest="$donttest or test_imap_autodelete_fully_downloaded_msg or test_immediate_autodelete"
# needs internet access (example.org)
donttest="$donttest or test_get_http_response"
# timing dependent, sending finishes too fast with a local relay
donttest="$donttest or test_background_fetch_does_not_wait_for_sending"
# rpc-server keeps more memory than the test allows in the build environment
donttest="$donttest or test_attachment_memory_is_returned"
%pytest -n 4 $ignore -k "not ($donttest)"
%else
# Without a relay only the offline tests can run
%pytest tests/test_something.py tests/test_securejoin.py tests/test_sql_schema_docs.py \
  -k "test_early_failure or test_email_address_validity or test_openrpc_command_line or test_shutdown or test_sleep or test_system_info or test_qr_scan_updates_new_relay_address or test_withdraw_securejoin_qr or test_documented"
%endif

%files %{python_files}
%license LICENSE
%doc deltachat-rpc-client/README.md
%{python_sitelib}/deltachat_rpc_client
%{python_sitelib}/deltachat_rpc_client-%{version}*.dist-info

%changelog
