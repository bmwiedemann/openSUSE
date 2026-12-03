# Copyright (c) 2018-2024 DuckDB Foundation
# This file is under MIT license.
%define __builder ninja
Name:           duckdb
Version:        1.5.6
Release:        0
Summary:        In-process SQL OLAP database management system
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND MIT AND Zlib
URL:            https://duckdb.org/
Source0:        https://github.com/duckdb/duckdb/archive/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja

# The CLI embeds the same bundled code as the shared library.
# concurrentqueue: Factory has no suitable standalone interface on all targets.
# fast_float: DuckDB's parsing grammar and range semantics differ from upstream.
# fastpforlib: DuckDB's storage bit-packing kernels have no Factory devel package.
# fmt: DuckDB's fork formats its portable signed and unsigned 128-bit types.
# fsst: No Factory devel package provides the storage API used by DuckDB.
# hyperloglog: The Redis-derived fork preserves legacy statistics serialization.
# jaro_winkler: Factory language bindings do not provide the required C++ API.
# jemalloc: DuckDB uses a separately prefixed and configured allocator.
# libpg_query: DuckDB uses a modified SQL grammar and C++ parse tree.
# parquet: DuckDB compiles patched Thrift metadata, not Arrow's Parquet API.
# pcg: Factory's standalone PCG package exposes a different C API.
# re2: Optimizer rewrites rely on parse-tree interfaces not shipped by re2-devel.
# ska_sort: No Factory devel package provides DuckDB's adapted sort.
# skiplist: The indexed C++ skip list for windowed quantiles is not packaged.
# tdigest: The C++ implementation used by approx_quantile is not packaged.
# vergesort: No Factory devel package provides DuckDB's adapted template.

# With this Linux build configuration, jemalloc requires 64-bit pointers.
%if "%{?__isa_bits}" == "64"
%define duckdb_jemalloc_provides Provides:       bundled(jemalloc)
%endif

%define duckdb_bundled_provides() \
Provides:       bundled(brotli) \
Provides:       bundled(concurrentqueue) \
Provides:       bundled(cpp-httplib) = 0.27.0 \
Provides:       bundled(fast_float) \
Provides:       bundled(fastpforlib) \
Provides:       bundled(fmt) = 6.1.2 \
Provides:       bundled(fsst) \
Provides:       bundled(hyperloglog) \
Provides:       bundled(jaro_winkler) \
%{?duckdb_jemalloc_provides} \
Provides:       bundled(libpg_query) \
Provides:       bundled(lz4) \
Provides:       bundled(mbedtls) \
Provides:       bundled(miniz) \
Provides:       bundled(parquet) \
Provides:       bundled(pcg) \
Provides:       bundled(pdqsort) \
Provides:       bundled(re2) \
Provides:       bundled(ska_sort) \
Provides:       bundled(skiplist) \
Provides:       bundled(snappy) \
Provides:       bundled(tdigest) \
Provides:       bundled(thrift) \
Provides:       bundled(utf8proc) \
Provides:       bundled(vergesort) \
Provides:       bundled(yyjson) \
Provides:       bundled(zstd)

%duckdb_bundled_provides

%description
DuckDB is an in-process SQL OLAP database management system. It is designed
for analytical workloads and supports complex SQL queries, vectorized execution,
and columnar storage. DuckDB is embeddable, fast, and ideal for data science,
analytics, and local processing.

%package devel
Summary:        Development files for DuckDB
Requires:       libduckdb1_5 = %{version}

%description devel
Development headers and CMake configuration files for DuckDB.

%package -n libduckdb1_5
Summary:        Shared library for DuckDB
%duckdb_bundled_provides

%description -n libduckdb1_5
The versioned shared library for DuckDB.

%post -n libduckdb1_5 -p /sbin/ldconfig
%postun -n libduckdb1_5 -p /sbin/ldconfig

%prep
%autosetup -n duckdb-%{version}

%build
%cmake \
    -DOVERRIDE_GIT_DESCRIBE=v%{version} \
    -DSET_DUCKDB_LIBRARY_VERSION=ON \
    -DBUILD_SHARED_LIBS=ON \
    -DBUILD_MAIN_DUCKDB_LIBRARY=ON \
    -DBUILD_SHELL=ON \
    -DBUILD_UNITTESTS=ON \
    -DENABLE_UNITTEST_CPP_TESTS=ON \
    -DENABLE_EXTENSION_AUTOLOADING=OFF \
    -DENABLE_EXTENSION_AUTOINSTALL=OFF

%cmake_build

%install
%cmake_install
rm %{buildroot}%{_libdir}/*.a

%check
cd %{__builddir}
./test/unittest "Test comment in CPP API"

%files
%license LICENSE
%doc README.md
%{_bindir}/duckdb

%files -n libduckdb1_5
%{_libdir}/libduckdb.so.1.5*

%files devel
%{_includedir}/duckdb/
%{_includedir}/duckdb.h
%{_includedir}/duckdb.hpp
%{_includedir}/duckdb_extension.h
%{_libdir}/libduckdb.so
%{_libdir}/cmake/DuckDB/

%changelog
