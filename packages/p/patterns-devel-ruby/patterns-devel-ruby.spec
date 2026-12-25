#
# spec file for package patterns-devel-ruby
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


%bcond_with betatest
Name:           patterns-devel-ruby
Version:        20261030
Release:        0
Summary:        Patterns for Installation (Ruby devel)
License:        MIT
URL:            https://github.com/openSUSE/patterns
Source0:        %{name}-rpmlintrc
BuildRequires:  patterns-rpm-macros

%description
This is an internal package that is used to create the patterns as part
of the installation source setup.  Installation of this package does
not make sense.

This particular package contains the Ruby development pattern.

################################################################################

%package devel_ruby
%pattern_development
Summary:        Ruby Development
Provides:       pattern() = devel_ruby
Provides:       pattern-icon() = pattern-ruby-devel
Provides:       pattern-order() = 3420
Provides:       pattern-visible()
# SECTION Runtime
Requires:       ruby
Requires:       rubygems
# /SECTION
# SECTION Development tools
Recommends:     ruby-devel
Recommends:     rubygem(bundler)
# /SECTION

%description devel_ruby
Tools and libraries for software development using the Ruby
programming language.

%files devel_ruby
%dir %{_docdir}/patterns
%{_docdir}/patterns/devel_ruby.txt

################################################################################

%prep

%build

%install
mkdir -p %{buildroot}%{_docdir}/patterns/
echo 'This file marks the pattern devel_ruby to be installed.' > %{buildroot}%{_docdir}/patterns/devel_ruby.txt

%changelog
