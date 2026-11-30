#
# spec file for package patterns-devel-osc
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
Name:           patterns-devel-osc
Version:        20261030
Release:        0
Summary:        Patterns for Installation (osc devel)
License:        MIT
URL:            https://github.com/openSUSE/patterns
Source0:        %{name}-rpmlintrc
BuildRequires:  patterns-rpm-macros

%description
This is an internal package that is used to create the patterns as part
of the installation source setup.  Installation of this package does
not make sense.

This particular package contains the pattern for building and developing osc.

################################################################################

%package devel_osc_build
%pattern_development
Summary:        Tools for Packaging with Open Build Service
Provides:       pattern() = devel_osc_build
Provides:       pattern-icon() = pattern-obs-devel
Provides:       pattern-order() = 3281
Provides:       pattern-visible()
Requires:       pattern() = basesystem
Requires:       osc
# SECTION Packaging tools
Recommends:     quilt
Recommends:     spec-cleaner
# /SECTION
# SECTION Lint and triage tools
Recommends:     rpmcrab
# /SECTION
# SECTION OBS source services
Recommends:     obs-service-download_files
Recommends:     obs-service-download_url
Recommends:     obs-service-extract_file
Recommends:     obs-service-recompress
Recommends:     obs-service-refresh_patches
Recommends:     obs-service-set_version
Recommends:     obs-service-source_validator
Recommends:     obs-service-tar_scm
Recommends:     obs-service-verify_file
Recommends:     spec-cleaner-format_spec_file
# /SECTION

%description devel_osc_build
Tools for checking out, patching, building and testing package via osc.

%files devel_osc_build
%dir %{_docdir}/patterns
%{_docdir}/patterns/devel_osc_build.txt

################################################################################

%prep

%build

%install
mkdir -p "%{buildroot}%{_docdir}/patterns"
echo 'This file marks the pattern devel_osc_build to be installed.' >"%{buildroot}%{_docdir}/patterns/devel_osc_build.txt"

%changelog
