#
# spec file for package zchunk
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2020 Neal Gompa <ngompa13@gmail.com>.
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


%global somajor 1
%global libname libzck%{somajor}
%global devname libzck-devel
Name:           zchunk
Version:        1.5.5
Release:        0
Summary:        Compressed file format that allows easy deltas
License:        BSD-2-Clause AND MIT
URL:            https://github.com/zchunk/zchunk
Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz
Source1:        zchunk-tests-run
BuildRequires:  meson >= 0.54.0
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
# ABI is unstable between components and ensures that patching doesn't break things
Requires:       %{libname} = %{version}-%{release}
Provides:       bundled(buzhash-urlblock) = 0.1

%description
zchunk is a compressed file format that splits the file into independent
chunks.  This allows you to only download the differences when downloading a
new version of the file, and also makes zchunk files efficient over rsync.
zchunk files are protected with strong checksums to verify that the file you
downloaded is in fact the file you wanted.

%package -n %{libname}
Summary:        Zchunk library

%description -n %{libname}
zchunk is a compressed file format that splits the file into independent
chunks.  This allows you to only download the differences when downloading a
new version of the file, and also makes zchunk files efficient over rsync.
zchunk files are protected with strong checksums to verify that the file you
downloaded is in fact the file you wanted.

This package contains the zchunk library, libzck.

%package -n %{devname}
Summary:        Headers for building against zchunk
Requires:       %{libname} = %{version}-%{release}
Provides:       %{name}-devel = %{version}-%{release}

%description -n %{devname}
zchunk is a compressed file format that splits the file into independent
chunks.  This allows you to only download the differences when downloading a
new version of the file, and also makes zchunk files efficient over rsync.
zchunk files are protected with strong checksums to verify that the file you
downloaded is in fact the file you wanted.

This package contains the headers necessary for building against the zchunk
library, libzck.

%if 0%{?debug_build} == 0 && 0%{?asan_build} == 0
%package tests
Summary:        Upstream testsuite for zchunk
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       rpm

%description tests
The upstream zchunk test suite, built from the same source as the
packages. It runs the installed zck, unzck, zckdl, zck_read_header and
zck_delta_size tools through the upstream test programs.

Run %{_libexecdir}/zchunk-tests/run to test the installed programs.
%endif

%prep
%autosetup -p1
# Remove bundled sha libraries
rm -rf src/lib/hash/sha*

%build
%meson -Dwith-openssl=enabled -Dwith-zstd=enabled
%meson_build

%install
%meson_install
# Install dictionary generation script
mkdir -p %{buildroot}%{_libexecdir}
install -p contrib/gen_xml_dictionary %{buildroot}%{_libexecdir}/zck_gen_xml_dictionary
%if 0%{?suse_version} >= 1600
%python3_fix_shebang_path %{buildroot}%{_libexecdir}/*
%endif
%if 0%{?debug_build} == 0 && 0%{?asan_build} == 0
# Install the upstream test helpers, data and runner
mkdir -p %{buildroot}%{_libexecdir}/zchunk-tests/bin
for t in empty optelems copy_chunks invalid_input_checksum read_single_chunk \
         read_single_comp_chunk shacheck exitcodecheck read_limits multipart \
         read_header_bounds; do
    test -x %{_vpath_builddir}/test/$t
    install -m 755 %{_vpath_builddir}/test/$t %{buildroot}%{_libexecdir}/zchunk-tests/bin/$t
done
mkdir -p %{buildroot}%{_libexecdir}/zchunk-tests/data
cp -a test/files/. %{buildroot}%{_libexecdir}/zchunk-tests/data/
# The runner creates this zero-length file itself
rm -f %{buildroot}%{_libexecdir}/zchunk-tests/data/zerolen.zck
install -m 755 %{SOURCE1} %{buildroot}%{_libexecdir}/zchunk-tests/run
run_script=%{buildroot}%{_libexecdir}/zchunk-tests/run
grep -q '@BINDIR@' "$run_script" || { echo "@BINDIR@ not found in $run_script" >&2; exit 1; }
sed -i 's|@BINDIR@|%{_bindir}|g' "$run_script"
%endif

%check
%meson_test

%post -n   %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md contrib
%{_bindir}/zck*
%{_bindir}/unzck
%{_libexecdir}/zck_gen_xml_dictionary
%{_mandir}/man1/unzck.1%{?ext_man}
%{_mandir}/man1/zck*.1%{?ext_man}

%files -n %{libname}
%license LICENSE
%{_libdir}/libzck.so.%{somajor}
%{_libdir}/libzck.so.%{version}

%files -n %{devname}
%doc zchunk_format.txt
%{_libdir}/libzck.so
%{_libdir}/pkgconfig/zck.pc
%{_includedir}/zck.h

%if 0%{?debug_build} == 0 && 0%{?asan_build} == 0
%files tests
%license LICENSE
%dir %{_libexecdir}/zchunk-tests
%dir %{_libexecdir}/zchunk-tests/bin
%dir %{_libexecdir}/zchunk-tests/data
%{_libexecdir}/zchunk-tests/bin/*
%{_libexecdir}/zchunk-tests/data/*
%{_libexecdir}/zchunk-tests/run
%endif

%changelog
