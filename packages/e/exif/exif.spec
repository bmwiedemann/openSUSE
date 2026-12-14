#
# spec file for package exif
#
# Copyright (c) 2024 SUSE LLC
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


Name:           exif
BuildRequires:  libexif-devel
BuildRequires:  pkgconfig
BuildRequires:  popt-devel
URL:            http://sourceforge.net/projects/libexif
Summary:        Small Command Line Utility to Show and Change EXIF Information in JPEG Files
License:        GPL-2.0-or-later
Group:          Productivity/Graphics/Other
Version:        0.6.22
Release:        0
BuildRoot:      %{_tmppath}/%{name}-%{version}-build
Source0:        %{name}-%{version}.tar.bz2
Source1:        exif-tests-run
Patch0:         0001-pass-in-unsinged-int-related-to-https-github.com-lib.patch
Patch1:         0001-second-fix-for-https-github.com-libexif-exif-issues-.patch

%description
Exif is a small command line utility to show and change EXIF
information hidden in JPEG files. It demonstrate the power of libexif
library.

%if !0%{?debug_build} && !0%{?asan_build}
%package tests
Summary:        Upstream test suite for exif
Group:          Productivity/Graphics/Other
Requires:       coreutils
Requires:       diffutils
Requires:       exif = %{version}-%{release}
Requires:       grep
Requires:       sed
BuildArch:      noarch

%description tests
The upstream test scripts that exercise the installed exif command line
tool. Run them with %{_libexecdir}/exif-tests/run.
%endif

%prep
%autosetup -p1

%build
%configure
make %{?_smp_mflags}

%check
make check

%install
make DESTDIR=${RPM_BUILD_ROOT}/ install
%find_lang %{name}

%if !0%{?debug_build} && !0%{?asan_build}
install -d %{buildroot}%{_libexecdir}/exif-tests/testdata
for t in check-add-tags.sh check-create-tags.sh check-help.sh \
         check-init-mandatory-tags.sh check-no-seek.sh \
         check-param-validity.sh check-required-file.sh \
         check-show-description.sh check-show-tag.sh \
         check-tag-description.sh check-thumbnail.sh check-version.sh; do
    install -m 0755 "test/$t" %{buildroot}%{_libexecdir}/exif-tests/
done
install -m 0644 test/testdata/no-exif.jpg \
    %{buildroot}%{_libexecdir}/exif-tests/testdata/
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/exif-tests/run
f=%{buildroot}%{_libexecdir}/exif-tests/run
grep -q '@BINDIR@' "$f" || { echo '@BINDIR@ not in $f' >&2; exit 1; }
grep -q '@TESTSDIR@' "$f" || { echo '@TESTSDIR@ not in $f' >&2; exit 1; }
sed -i -e "s|@BINDIR@|%{_bindir}|g" \
    -e "s|@TESTSDIR@|%{_libexecdir}/exif-tests|g" "$f"
%endif

%files -f %{name}.lang
%defattr(-,root,root)
/usr/bin/exif
%doc %{_mandir}/man1/exif.1.gz

%if !0%{?debug_build} && !0%{?asan_build}
%files tests
%defattr(-,root,root)
%dir %{_libexecdir}/exif-tests
%dir %{_libexecdir}/exif-tests/testdata
%{_libexecdir}/exif-tests/run
%{_libexecdir}/exif-tests/check-add-tags.sh
%{_libexecdir}/exif-tests/check-create-tags.sh
%{_libexecdir}/exif-tests/check-help.sh
%{_libexecdir}/exif-tests/check-init-mandatory-tags.sh
%{_libexecdir}/exif-tests/check-no-seek.sh
%{_libexecdir}/exif-tests/check-param-validity.sh
%{_libexecdir}/exif-tests/check-required-file.sh
%{_libexecdir}/exif-tests/check-show-description.sh
%{_libexecdir}/exif-tests/check-show-tag.sh
%{_libexecdir}/exif-tests/check-tag-description.sh
%{_libexecdir}/exif-tests/check-thumbnail.sh
%{_libexecdir}/exif-tests/check-version.sh
%{_libexecdir}/exif-tests/testdata/no-exif.jpg
%license COPYING
%endif

%changelog
