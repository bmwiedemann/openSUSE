#
# spec file for package cabal-install
#
# Copyright (c) 2026 SUSE LLC and contributors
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


# cabal-install 3.18 needs newer versions of Cabal and semaphore-compat than
# ghc ships. We build those libraries, all libraries that have to be built
# against them, and all libraries that nothing but cabal-install uses into a
# private package database and link them statically into the cabal
# executable. None of the bundled libraries are installed.
%global Cabal_ver 3.18.2.0
%global semaphore_compat_ver 2.0.1
%global hooks_exe_ver 3.18
%global solver_ver 3.18.1.0
%global atomic_counter_ver 0.1.2.4
%global directory_ospath_streaming_ver 0.3
%global tar_ver 0.7.2.0
%global cryptohash_sha256_ver 0.11.102.1
%global ed25519_ver 0.0.5.0
%global hackage_security_ver 0.6.4.0
%global echo_ver 0.1.4
%global resolv_ver 0.2.0.3
%global HTTP_ver 4000.5.0
# The bundled libraries in build order.
%global bundled Cabal-syntax-%{Cabal_ver} Cabal-%{Cabal_ver} semaphore-compat-%{semaphore_compat_ver} hooks-exe-%{hooks_exe_ver} cabal-install-solver-%{solver_ver} atomic-counter-%{atomic_counter_ver} directory-ospath-streaming-%{directory_ospath_streaming_ver} tar-%{tar_ver} cryptohash-sha256-%{cryptohash_sha256_ver} ed25519-%{ed25519_ver} hackage-security-%{hackage_security_ver} echo-%{echo_ver} resolv-%{resolv_ver} HTTP-%{HTTP_ver}

# Configure all packages with --user and let Setup programs see the user
# package database that holds the bundled libraries.
%global ghc_subpackaging 1

Name:           cabal-install
Version:        3.18.2.0
Release:        0
Summary:        The command-line interface for Cabal and Hackage
License:        Apache-2.0 AND BSD-3-Clause AND GPL-2.0-or-later AND MIT
URL:            https://hackage.haskell.org/package/%{name}
Source0:        https://hackage.haskell.org/package/%{name}-%{version}/%{name}-%{version}.tar.gz
Source1:        https://hackage.haskell.org/package/Cabal-syntax-%{Cabal_ver}/Cabal-syntax-%{Cabal_ver}.tar.gz
Source2:        https://hackage.haskell.org/package/Cabal-%{Cabal_ver}/Cabal-%{Cabal_ver}.tar.gz
Source3:        https://hackage.haskell.org/package/semaphore-compat-%{semaphore_compat_ver}/semaphore-compat-%{semaphore_compat_ver}.tar.gz
Source4:        https://hackage.haskell.org/package/hooks-exe-%{hooks_exe_ver}/hooks-exe-%{hooks_exe_ver}.tar.gz
Source5:        https://hackage.haskell.org/package/cabal-install-solver-%{solver_ver}/cabal-install-solver-%{solver_ver}.tar.gz
Source6:        https://hackage.haskell.org/package/hackage-security-%{hackage_security_ver}/hackage-security-%{hackage_security_ver}.tar.gz
Source7:        https://hackage.haskell.org/package/atomic-counter-%{atomic_counter_ver}/atomic-counter-%{atomic_counter_ver}.tar.gz
Source8:        https://hackage.haskell.org/package/directory-ospath-streaming-%{directory_ospath_streaming_ver}/directory-ospath-streaming-%{directory_ospath_streaming_ver}.tar.gz
Source9:        https://hackage.haskell.org/package/tar-%{tar_ver}/tar-%{tar_ver}.tar.gz
Source10:       https://hackage.haskell.org/package/cryptohash-sha256-%{cryptohash_sha256_ver}/cryptohash-sha256-%{cryptohash_sha256_ver}.tar.gz
Source11:       https://hackage.haskell.org/package/ed25519-%{ed25519_ver}/ed25519-%{ed25519_ver}.tar.gz
Source12:       https://hackage.haskell.org/package/echo-%{echo_ver}/echo-%{echo_ver}.tar.gz
Source14:       https://hackage.haskell.org/package/resolv-%{resolv_ver}/resolv-%{resolv_ver}.tar.gz
Source15:       https://hackage.haskell.org/package/HTTP-%{HTTP_ver}/HTTP-%{HTTP_ver}.tar.gz
# Hackage revisions of the bundled .cabal files.
Source20:       https://hackage.haskell.org/package/directory-ospath-streaming-%{directory_ospath_streaming_ver}/revision/1.cabal#/directory-ospath-streaming.cabal
Source21:       https://hackage.haskell.org/package/cryptohash-sha256-%{cryptohash_sha256_ver}/revision/6.cabal#/cryptohash-sha256.cabal
Source22:       https://hackage.haskell.org/package/ed25519-%{ed25519_ver}/revision/9.cabal#/ed25519.cabal
Source23:       https://hackage.haskell.org/package/HTTP-%{HTTP_ver}/revision/1.cabal#/HTTP.cabal
BuildRequires:  alex
BuildRequires:  chrpath
BuildRequires:  ghc-Cabal-devel
BuildRequires:  ghc-array-devel
BuildRequires:  ghc-async-devel
BuildRequires:  ghc-base-devel
BuildRequires:  ghc-base16-bytestring-devel
BuildRequires:  ghc-base64-bytestring-devel
BuildRequires:  ghc-binary-devel
BuildRequires:  ghc-bytestring-devel
BuildRequires:  ghc-containers-devel
BuildRequires:  ghc-deepseq-devel
BuildRequires:  ghc-directory-devel
BuildRequires:  ghc-edit-distance-devel
BuildRequires:  ghc-exceptions-devel
BuildRequires:  ghc-file-io-devel
BuildRequires:  ghc-filepath-devel
BuildRequires:  ghc-mtl-devel
BuildRequires:  ghc-network-devel
BuildRequires:  ghc-network-uri-devel
BuildRequires:  ghc-open-browser-devel
BuildRequires:  ghc-os-string-devel
BuildRequires:  ghc-parsec-devel
BuildRequires:  ghc-pretty-devel
BuildRequires:  ghc-process-devel
BuildRequires:  ghc-random-devel
BuildRequires:  ghc-regex-base-devel
BuildRequires:  ghc-regex-posix-devel
BuildRequires:  ghc-rpm-macros >= 2.9.2
BuildRequires:  ghc-safe-exceptions-devel
BuildRequires:  ghc-stm-devel
BuildRequires:  ghc-template-haskell-devel
BuildRequires:  ghc-text-devel
BuildRequires:  ghc-time-devel
BuildRequires:  ghc-transformers-devel
BuildRequires:  ghc-unix-devel
BuildRequires:  ghc-zlib-devel
# The cabal-install library is no longer shipped.
Obsoletes:      ghc-%{name} < %{version}-%{release}
Obsoletes:      ghc-%{name}-devel < %{version}-%{release}
Obsoletes:      ghc-%{name}-doc < %{version}-%{release}
ExcludeArch:    %{ix86}

%description
The 'cabal' command-line program simplifies the process of managing Haskell
software by automating the fetching, configuration, compilation and
installation of Haskell libraries and programs.

%prep
%setup -q -c -T -a0 -a1 -a2 -a3 -a4 -a5 -a6 -a7 -a8 -a9 -a10 -a11 -a12 -a14 -a15
cp -p %{SOURCE20} directory-ospath-streaming-%{directory_ospath_streaming_ver}/
cp -p %{SOURCE21} cryptohash-sha256-%{cryptohash_sha256_ver}/
cp -p %{SOURCE22} ed25519-%{ed25519_ver}/
cp -p %{SOURCE23} HTTP-%{HTTP_ver}/
# Cabal and cabal-install exclude process-1.6.26.1, which ghc ships, because
# it segfaults on macOS (https://github.com/haskell/cabal/issues/11465). Linux
# is not affected.
for i in Cabal-%{Cabal_ver} %{name}-%{version}; do
  pushd $i
  cabal-tweak-dep-ver process '< 1.6.24 || == 1.6.26.0 || >= 1.6.26.2 && < 1.7' '< 1.7'
  popd
done
# Collect the license files of all packages. hooks-exe and semaphore-compat
# ship none.
cp -p %{name}-%{version}/LICENSE LICENSE
for i in %{bundled}; do
  for f in $i/LICENSE*; do
    if [ -f "$f" ]; then
      cp -p "$f" "$(basename "$f" | sed -e "s/^LICENSE/LICENSE.$i/")"
    fi
  done
done

%build
HOME=$PWD
for i in %{bundled}; do
  name=$(echo $i | sed -e 's/\(.*\)-.*/\1/')
  ver=$(echo $i | sed -e 's/.*-\(.*\)/\1/')
  # The flags match those of the package set; ghc ships Cabal-syntax 3.16,
  # too, so hackage-security must be pinned to the bundled version.
  case $name in
    atomic-counter)             cabal_configure_extra_options="-f-dev -f-no-cmm" ;;
    directory-ospath-streaming) cabal_configure_extra_options="-fos-string" ;;
    cryptohash-sha256)          cabal_configure_extra_options="-f-exe -fuse-cbits" ;;
    ed25519)                    cabal_configure_extra_options="-fno-donna -f-test-doctests -f-test-hlint -f-test-properties" ;;
    hackage-security)           cabal_configure_extra_options="-fCabal-syntax --constraint=Cabal-syntax==%{Cabal_ver}" ;;
    echo)                       cabal_configure_extra_options="-f-example" ;;
    HTTP)                       cabal_configure_extra_options="-f-conduit10 -f-warn-as-error -f-warp-tests" ;;
    *)                          cabal_configure_extra_options= ;;
  esac
  cd $i
  %ghc_lib_build_without_haddock -P $name $ver
  ./Setup register --inplace
  cd ..
done
cd %{name}-%{version}
cabal_configure_extra_options="-f-git-rev -f-legacy-comparison -fnative-dns"
%ghc_bin_build

%install
cd %{name}-%{version}
%ghc_bin_install
# Drop the cabal-install library; only the executable is shipped.
rm -rf %{buildroot}%{ghclibdir}
mkdir -p %{buildroot}%{_mandir}/man1
%{buildroot}%{_bindir}/cabal man --raw >%{buildroot}%{_mandir}/man1/cabal.1

%files
%license LICENSE LICENSE.*
%doc %{name}-%{version}/ChangeLog.md %{name}-%{version}/README.md
%{_bindir}/cabal
%{_mandir}/man1/cabal.1%{?ext_man}

%changelog
