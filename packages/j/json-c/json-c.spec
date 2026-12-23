#
# spec file for package json-c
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


%define libname libjson-c
%define libsoname %{libname}5
%define jc_tests test1 test2 test4 testReplaceExisting test_cast test_charcase test_compare test_deep_copy test_deep_nesting test_double_serializer test_float test_int_add test_int_get test_locale test_null test_parse test_parse_int64 test_printbuf test_set_serializer test_set_value test_strerror test_util_file test_visit test_object_iterator test_json_pointer test_safe_json_pointer_set test_json_patch test_json_parse_cli
%define jc_test_bins test1 test2 test4 testReplaceExisting test_cast test_charcase test_compare test_deep_copy test_deep_nesting test_double_serializer test_float test_int_add test_int_get test_locale test_null test_parse test_parse_int64 test_printbuf test_set_serializer test_set_value test_strerror test_util_file test_visit test_object_iterator test_json_pointer test_safe_json_pointer_set test_json_patch test1Formatted test2Formatted
Name:           json-c
Version:        0.19
Release:        0
Summary:        JSON implementation in C
License:        MIT
Group:          Development/Libraries/C and C++
URL:            https://github.com/json-c/json-c
Source0:        https://github.com/json-c/json-c/archive/json-c-%{version}.tar.gz
Source1:        baselibs.conf
Source2:        json-c-tests.run
Patch1:         no-xxd.patch
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  libtool
BuildRequires:  pkg-config
#!BuildIgnore:  xxd

%description
JSON-C implements a reference counting object model that allows you to
easily construct JSON objects in C, output them as JSON formatted
strings and parse JSON formatted strings back into the C
representation of JSON objects.

%package -n %{libsoname}
Summary:        JSON-C shared library
Group:          System/Libraries

%description -n %{libsoname}
JSON-C implements a reference counting object model that allows you to
easily construct JSON objects in C, output them as JSON formatted
strings and parse JSON formatted strings back into the C
representation of JSON objects.

This package includes the JSON library.

%package devel
Summary:        Development headers and libraries for json-c
Group:          Development/Libraries/C and C++
Requires:       %{libsoname} = %{version}
Provides:       libjson-devel = %{version}
Obsoletes:      libjson-devel < %{version}
Provides:       libjson-c-devel = %{version}
Obsoletes:      libjson-c-devel < %{version}

%description devel
JSON-C implements a reference counting object model that allows you to
easily construct JSON objects in C, output them as JSON formatted
strings and parse JSON formatted strings back into the C
representation of JSON objects.

This package includes header files and scripts needed for developers
using the json-c library

%package doc
Summary:        Documentation files
Group:          Documentation/Other
Provides:       libjson-doc = %{version}
Obsoletes:      libjson-doc < %{version}
Provides:       libjson-c-doc = %{version}
Obsoletes:      libjson-c-doc < %{version}
BuildArch:      noarch

%description doc
JSON-C implements a reference counting object model that allows you to
easily construct JSON objects in C, output them as JSON formatted
strings and parse JSON formatted strings back into the C
representation of JSON objects.

This package includes the json-c documentation.

%package tests
Summary:        Upstream test suite for json-c
Group:          Development/Libraries/C and C++
Requires:       coreutils
Requires:       diffutils
Requires:       grep
Requires:       sed
Requires:       which

%description tests
This package contains the upstream functional test suite for json-c,
together with a small runner. It tests the installed library and the
json_parse tool against the installed files.

Run %{_libexecdir}/json-c-tests/run to execute the tests.

%prep
%autosetup -p1 -n %{name}-json-c-%{version}

%build
# Build a second copy of the test programs in its own build directory
# without a build-tree RPATH, so the installed tests load the installed
# library instead of the build tree.
jc_pmap=
echo 'int main(void){return 0;}' | cc -ffile-prefix-map=/x=. -x c - -o /dev/null 2>/dev/null && jc_pmap="-ffile-prefix-map=$PWD=."
%{__cmake} -S . -B build-tests \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_LIBDIR=%{_libdir} \
    -DCMAKE_SKIP_BUILD_RPATH=ON \
    -DENABLE_THREADING=ON \
    -DENABLE_RDRAND=ON \
    -DCMAKE_C_FLAGS="${CFLAGS:-%{optflags}} $jc_pmap" \
    -DCMAKE_EXE_LINKER_FLAGS="%{?build_ldflags}"
%{__cmake} --build build-tests --parallel
%cmake \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} \
    -DCMAKE_INSTALL_LIBDIR=%{_libdir} \
    -DENABLE_THREADING=ON \
    -DENABLE_RDRAND=ON
%cmake_build

%check
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}
%ctest

%install
%cmake_install
find %{buildroot} -type f -name "*.la" -delete -print
# create a compatibilty pkg-config file for software needing it
(cd %{buildroot}%{_libdir}/pkgconfig && ln -s json-c.pc json.pc)
mkdir -p "%{buildroot}%{_docdir}/%{name}-doc"
cp -R doc/html "%{buildroot}%{_docdir}/%{name}-doc"
%fdupes %{buildroot}%{_docdir}

# Install the upstream tests and their data for the -tests subpackage.
install -d %{buildroot}%{_libexecdir}/json-c-tests/tests
install -d %{buildroot}%{_libexecdir}/json-c-tests/apps
for t in %{jc_test_bins}; do
    install -m 0755 build-tests/tests/"$t" %{buildroot}%{_libexecdir}/json-c-tests/tests/
done
install -m 0755 build-tests/apps/json_parse %{buildroot}%{_libexecdir}/json-c-tests/apps/
for t in %{jc_tests}; do
    install -m 0755 tests/"$t".test %{buildroot}%{_libexecdir}/json-c-tests/tests/
done
install -m 0755 tests/test-defs.sh %{buildroot}%{_libexecdir}/json-c-tests/tests/
install -m 0644 tests/*.expected tests/*.json %{buildroot}%{_libexecdir}/json-c-tests/tests/
install -m 0755 %{SOURCE2} %{buildroot}%{_libexecdir}/json-c-tests/run
sed -i 's|@LIBDIR@|%{_libdir}|g' %{buildroot}%{_libexecdir}/json-c-tests/run
grep -q '^LD_LIBRARY_PATH="%{_libdir}' %{buildroot}%{_libexecdir}/json-c-tests/run || { echo "LD_LIBRARY_PATH placeholder not replaced" >&2; exit 1; }

%ldconfig_scriptlets -n %{libsoname}

%files -n %{libsoname}
%{_libdir}/%{libname}.so.*
%license COPYING

%files devel
%{_libdir}/%{libname}.so
%{_includedir}/json-c
%{_libdir}/pkgconfig/*.pc
%dir %{_libdir}/cmake/json-c
%{_libdir}/cmake/json-c/json-c-config.cmake
%{_libdir}/cmake/json-c/json-c-targets-none.cmake
%{_libdir}/cmake/json-c/json-c-targets.cmake

%files doc
%license COPYING
%doc AUTHORS ChangeLog README README.html
%doc %{_docdir}/%{name}-doc

%files tests
%license COPYING
%{_libexecdir}/json-c-tests/

%changelog
