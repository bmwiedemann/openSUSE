#
# spec file for package obs-service-cpm_cache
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


Name:           obs-service-cpm_cache
Version:        0.1.0
Release:        0
Summary:        OBS source service to cache CPM.cmake dependencies
License:        GPL-3.0-only
URL:            https://github.com/openSUSE/obs-service-cpm_cache
Source:         %{name}-%{version}.tar.gz
Requires:       cmake
Requires:       python3 >= 3.12
BuildArch:      noarch

%description
An OBS source service that downloads and archives dependencies managed by
CPM.cmake, allowing CMake projects to build offline.

%prep
%setup -q

%build

%install
install -D -m 0755 cpm_cache %{buildroot}%{_prefix}/lib/obs/service/cpm_cache
install -D -m 0644 cpm_cache.service %{buildroot}%{_prefix}/lib/obs/service/cpm_cache.service

%files
%doc README.md
%license LICENSE
%dir %{_prefix}/lib/obs
%dir %{_prefix}/lib/obs/service
%{_prefix}/lib/obs/service/cpm_cache
%{_prefix}/lib/obs/service/cpm_cache.service

%changelog
