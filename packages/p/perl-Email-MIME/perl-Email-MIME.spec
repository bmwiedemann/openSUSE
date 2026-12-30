#
# spec file for package perl-Email-MIME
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


%define cpan_name Email-MIME
Name:           perl-Email-MIME
Version:        1.956.0
Release:        0
# 1.956 -> normalize -> 1.956.0
%define cpan_version 1.956
License:        Artistic-1.0 OR GPL-1.0-or-later
Summary:        Easy MIME message handling
URL:            https://metacpan.org/release/%{cpan_name}
Source0:        https://cpan.metacpan.org/authors/id/R/RJ/RJBS/%{cpan_name}-%{cpan_version}.tar.gz
Source1:        cpanspec.yml
Source100:      README.md
BuildArch:      noarch
BuildRequires:  perl
BuildRequires:  perl-macros
BuildRequires:  perl(Email::Address::XS) >= 1.60
BuildRequires:  perl(Email::MIME::ContentType) >= 1.29
BuildRequires:  perl(Email::MIME::Encodings) >= 1.314
BuildRequires:  perl(Email::MessageID)
BuildRequires:  perl(Email::Simple) >= 2.220
BuildRequires:  perl(Email::Simple::Creator)
BuildRequires:  perl(Email::Simple::Header)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.78
BuildRequires:  perl(MIME::Types) >= 1.130
BuildRequires:  perl(Module::Runtime)
BuildRequires:  perl(Test::More) >= 0.96
BuildRequires:  perl(parent)
Requires:       perl(Email::Address::XS) >= 1.60
Requires:       perl(Email::MIME::ContentType) >= 1.29
Requires:       perl(Email::MIME::Encodings) >= 1.314
Requires:       perl(Email::MessageID)
Requires:       perl(Email::Simple) >= 2.220
Requires:       perl(Email::Simple::Creator)
Requires:       perl(Email::Simple::Header)
Requires:       perl(MIME::Types) >= 1.130
Requires:       perl(Module::Runtime)
Requires:       perl(parent)
Provides:       perl(Email::MIME) = %{version}
Provides:       perl(Email::MIME::Creator) = %{version}
Provides:       perl(Email::MIME::Encode) = %{version}
Provides:       perl(Email::MIME::Header) = %{version}
Provides:       perl(Email::MIME::Header::AddressList) = %{version}
Provides:       perl(Email::MIME::Modifier) = %{version}
%undefine       __perllib_provides
%{perl_requires}

%description
This is an extension of the Email::Simple module, to handle MIME encoded
messages. It takes a message as a string, splits it up into its constituent
parts, and allows you access to various parts of the message. Headers are
decoded from MIME encoding.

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
%doc Changes README
%license LICENSE

%changelog
