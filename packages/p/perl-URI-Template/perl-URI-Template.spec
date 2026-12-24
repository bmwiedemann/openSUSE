#
# spec file for package perl-URI-Template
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


%define cpan_name URI-Template
Name:           perl-URI-Template
Version:        0.250.0
Release:        0
# 0.25 -> normalize -> 0.250.0
%define cpan_version 0.25
License:        Artistic-1.0 OR GPL-1.0-or-later
Summary:        Object for handling URI templates (RFC 6570)
URL:            https://metacpan.org/release/%{cpan_name}
Source0:        https://cpan.metacpan.org/authors/id/B/BR/BRICAS/%{cpan_name}-%{cpan_version}.tar.gz
Source1:        cpanspec.yml
Source100:      README.md
BuildArch:      noarch
BuildRequires:  perl
BuildRequires:  perl-macros
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.59
BuildRequires:  perl(URI)
BuildRequires:  perl(URI::Escape)
Requires:       perl(URI)
Requires:       perl(URI::Escape)
Provides:       perl(URI::Template) = %{version}
%undefine       __perllib_provides
%{perl_requires}

%description
This module provides a wrapper around URI templates as described in RFC
6570: http://tools.ietf.org/html/rfc6570.

%prep
%autosetup -n %{cpan_name}-%{cpan_version} -p1

%build
PERL_USE_UNSAFE_INC=1 perl Makefile.PL INSTALLDIRS=vendor
%make_build

%check
make test

%install
%perl_make_install
%perl_process_packlist
%perl_gen_filelist

%files -f %{name}.files
%doc Changes README

%changelog
