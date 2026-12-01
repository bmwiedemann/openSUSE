#
# spec file for package perl-IO-Socket-SSL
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


%define cpan_name IO-Socket-SSL
Name:           perl-IO-Socket-SSL
Version:        2.99.0
Release:        0
# 2.099 -> normalize -> 2.99.0
%define cpan_version 2.099
License:        Artistic-1.0 OR GPL-1.0-or-later
Summary:        Nearly transparent SSL encapsulation for IO::Socket::INET
URL:            https://metacpan.org/release/%{cpan_name}
Source0:        https://cpan.metacpan.org/authors/id/S/SU/SULLR/%{cpan_name}-%{cpan_version}.tar.gz
Source1:        cpanspec.yml
Source100:      README.md
# CVE-2026-129891: it can let an on-path attacker choose the installed public suffix list because update_self_from_url fetches it over cleartext HTTP with no integrity check. [bsc#1290791]|CVE-2026-129892: allow code injection via a fetched list line [bsc#1290790]
Patch0:       perl-IO-Socket-SSL-CVE-2026-129891,129892.patch
BuildArch:      noarch
BuildRequires:  perl
BuildRequires:  perl-macros
BuildRequires:  perl(Net::SSLeay) >= 1.460
Requires:       perl(Net::SSLeay) >= 1.460
Provides:       perl(IO::Socket::SSL) = %{version}
Provides:       perl(IO::Socket::SSL::Intercept) = 2.56.0
Provides:       perl(IO::Socket::SSL::OCSP_Cache)
Provides:       perl(IO::Socket::SSL::OCSP_Resolver)
Provides:       perl(IO::Socket::SSL::PublicSuffix)
Provides:       perl(IO::Socket::SSL::SSL_Context)
Provides:       perl(IO::Socket::SSL::SSL_HANDLE)
Provides:       perl(IO::Socket::SSL::Session_Cache)
Provides:       perl(IO::Socket::SSL::Trace)
Provides:       perl(IO::Socket::SSL::Utils) = 2.15.0
%undefine       __perllib_provides
%{perl_requires}

%description
IO::Socket::SSL makes using SSL/TLS much easier by wrapping the necessary
functionality into the familiar IO::Socket interface and providing secure
defaults whenever possible. This way, existing applications can be made
SSL-aware without much effort, at least if you do blocking I/O and don't
use select or poll.

But, under the hood, SSL is a complex beast. So there are lots of methods
to make it do what you need if the default behavior is not adequate.
Because it is easy to inadvertently introduce critical security bugs or
just hard to debug problems, I would recommend studying the following
documentation carefully.

The documentation consists of the following parts:

* * "Essential Information About SSL/TLS"

* * "Basic SSL Client"

* * "Basic SSL Server"

* * "Common Usage Errors"

* * "Common Problems with SSL"

* * "Using Non-Blocking Sockets"

* * "Advanced Usage"

* * "Integration Into Own Modules"

* * "Description Of Methods"

Additional documentation can be found in

* * IO::Socket::SSL::Intercept - Doing Man-In-The-Middle with SSL

* * IO::Socket::SSL::Utils - Useful functions for certificates etc

%prep
%autosetup -n %{cpan_name}-%{cpan_version} -p1

find . -type f ! -path "*/t/*" ! -name "*.pl" ! -path "*/bin/*" ! -path "*/script/*" ! -path "*/scripts/*" ! -name "configure" -print0 | xargs -0 chmod 644

%build
perl Makefile.PL INSTALLDIRS=vendor
%make_build

%check
make test

%install
%perl_make_install
%perl_process_packlist
%perl_gen_filelist

%files -f %{name}.files
%doc BUGS Changes docs example README

%changelog
