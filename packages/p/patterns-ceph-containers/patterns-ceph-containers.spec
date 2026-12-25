#
# spec file for package patterns-ceph-containers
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


Name:           patterns-ceph-containers
Version:        1.0
Release:        0
Summary:        Patterns for the Ceph containers
License:        MIT
URL:            https://github.com/openSUSE/patterns
Source:         %{name}-rpmlintrc
ExclusiveArch:  x86_64 %{arm32} aarch64 ppc64le s390x riscv64

%description
This is an internal package that is used to create the patterns as part
of the installation source setup. Installation of this package does
not make sense.

%package ceph_base
Summary:        Ceph base
Provides:       pattern() = ceph_base
Provides:       pattern-category() = Containers
Provides:       pattern-icon() = pattern-generic
Provides:       pattern-order() = 2990
Provides:       pattern-visible()
# SECTION Ceph components
Requires:       ceph
Requires:       ceph-base
Requires:       ceph-common
Requires:       ceph-fuse
Requires:       ceph-grafana-dashboards
Requires:       ceph-iscsi
Requires:       ceph-mds
Requires:       ceph-mgr
Requires:       ceph-mgr-cephadm
Requires:       ceph-mgr-dashboard
Requires:       ceph-mgr-diskprediction-local
Requires:       ceph-mgr-rook
Requires:       ceph-mon
Requires:       ceph-osd
Requires:       ceph-prometheus-alerts
Requires:       ceph-radosgw
Requires:       cephadm
Requires:       rbd-mirror
Requires:       rbd-nbd
Requires:       tcmu-runner-handler-rbd
# /SECTION
# SECTION System support
Requires:       ca-certificates
Requires:       e2fsprogs
Requires:       gptfdisk
Requires:       kmod
Requires:       lvm2
# /SECTION

%description ceph_base
This provides the base for the Ceph, Rook, Ceph CSI driver packages and
containers.

%prep
# empty on purpose

%build
# empty on purpose

%install
mkdir -p %{buildroot}%{_docdir}/patterns-ceph-containers/
echo 'This file marks the pattern ceph-base to be installed.' >%{buildroot}%{_docdir}/patterns-ceph-containers/ceph_base.txt

%files ceph_base
%dir %{_docdir}/patterns-ceph-containers
%{_docdir}/patterns-ceph-containers/ceph_base.txt

%changelog
