#
# spec file for package rubygem-sentry-rails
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


#
# This file was generated with a gem2rpm.yml and not just plain gem2rpm.
# All sections marked as MANUAL, license headers, summaries and descriptions
# can be maintained in that file. Please consult this file before editing any
# of those fields
#

Name:           rubygem-sentry-rails
Version:        7.3.0
Release:        0
%define mod_name sentry-rails
%define mod_full_name %{mod_name}-%{version}
# MANUAL
BuildRequires:  fdupes
# /MANUAL
BuildRequires:  %{ruby >= 2.7}
BuildRequires:  %{rubygem gem2rpm}
BuildRequires:  ruby-macros >= 5
URL:            https://github.com/getsentry/sentry-ruby/tree/7.3.0/sentry-rails
Source:         https://rubygems.org/gems/%{mod_full_name}.gem
Source1:        gem2rpm.yml
Summary:        A gem that provides Rails integration for the Sentry error logger
License:        MIT

%description
A gem that provides Rails integration for the Sentry error logger.

%prep

%build

%install
%gem_install \
  --no-rdoc --no-ri \
  --doc-files="CHANGELOG.md LICENSE.txt README.md" \
  -f
# MANUAL
# Version control and tool files of upstream's repository (as rubygem-yard)
find %{buildroot}%{_libdir}/ruby/gems \( -name .gitignore -o -name .rspec -o -name .yardopts \) | xargs rm -rf
# Development scripts run with "#!/usr/bin/env bash"
rm %{buildroot}%{_libdir}/ruby/gems/*/gems/%{mod_full_name}/bin/{setup,test}
# Identical lock files (as rubygem-rack)
%fdupes %{buildroot}%{_libdir}/ruby/gems/*/gems/%{mod_full_name}/
# /MANUAL


%gem_packages

%changelog
