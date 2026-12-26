#
# spec file for package perl-Net-Netmask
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


%define cpan_name Net-Netmask
Name:           perl-Net-Netmask
Version:        3.1.0
Release:        0
# 3.001 -> normalize -> 3.1.0
%define cpan_version 3.001
License:        Artistic-1.0 OR GPL-1.0-or-later
Summary:        Understand and manipulate IP netmasks
URL:            https://metacpan.org/release/%{cpan_name}
Source0:        https://cpan.metacpan.org/authors/id/J/JM/JMASLAK/%{cpan_name}-%{cpan_version}.tar.gz
Source1:        cpanspec.yml
Source100:      README.md
BuildArch:      noarch
BuildRequires:  perl
BuildRequires:  perl-macros
BuildRequires:  perl(Math::BigInt) >= 1.999811
BuildRequires:  perl(Test2::V0) >= 0.000111
BuildRequires:  perl(Test::UseAllModules) >= 0.170
Requires:       perl(Math::BigInt) >= 1.999811
Provides:       perl(Net::Netmask) = %{version}
%undefine       __perllib_provides
Recommends:     perl(AnyEvent) >= 7.140
%{perl_requires}

%description
Net::Netmask parses and understands IPv4 and IPv6 CIDR blocks (see
https://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing for more
information on CIDR blocks). It's built with an object-oriented interface,
with functions being methods that operate on a Net::Netmask object.

These methods provide nearly all types of information about a network block
that you might want.

There are also functions to insert a network block into a table and then
later lookup network blocks by IP address using that table. There are
functions to turn an IP address range into a list of CIDR blocks. There are
functions to turn a list of CIDR blocks into a list of IP addresses.

There is a function for sorting by text IP address.

All functions except sort_by_ip_address understand both IPv4 and IPv6.
Matches, finds and contains() return false when an IPv4 address or block is
compared with an IPv6 one.

IPv6 addresses are returned in the form recommended by RFC 5952: lowercase,
without leading zeros, and with the longest run of two or more zero groups
shortened to "::". A single zero group is not shortened.

IPv6 support was added in 1.9104.

%prep
%autosetup -n %{cpan_name}-%{cpan_version} -p1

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
%doc Changes CODE_OF_CONDUCT.md CONTRIBUTING README SECURITY.md TODO
%license LICENSE

%changelog
