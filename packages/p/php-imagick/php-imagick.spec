#
# spec file for package php-imagick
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


%define pkg_name    imagick

%define flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "" || (0%{?suse_version} >= 1550 && "%{flavor}" == "php7")
%define php_name php
ExclusiveArch:  do-not-build
%else
%define php_name %{flavor}
%endif
%if 0%{?suse_version} <= 1500
%define php_extdir  %(%{__php_config} --extension-dir)
%define php_cfgdir  %{_sysconfdir}/%{php_name}/conf.d
%endif

Name:           %{php_name}-%{pkg_name}
Version:        3.8.1
Release:        0
Summary:        Wrapper to the ImageMagick library
License:        PHP-3.01
Group:          Productivity/Networking/Web/Servers
URL:            https://pecl.php.net/package/imagick
Source0:        https://pecl.php.net/get/%{pkg_name}-%{version}.tgz
Source1:        php-%{pkg_name}-rpmlintrc
# SUSE: Make build reproduceable
Patch0:         imagick-reproducible.patch
# PATCH-FIX-UPSTREAM - XtOffsetOf removed in PHP 8.6
Patch1:         imagick-xtoffsetof-removed-PHP-8.6.patch
# PATCH-FIX-OPENSUSE - test expected to fail because of resource limits in policy.xml
Patch10:        imagick-xfail-test014.patch
# PATCH-FIX-OPENSUSE - skip test for Imagick >= 7.1.2 due to changes in similarity
Patch11:        imagick-skip-test024.patch
#
# The patches below are not applied by autosetup/autosetup, but depending on the version of
# ImageMagick installed
#
# PATCH-FIX-OPENSUSE - skip test for ImageMagick >= 7.1.2 due to changes in security policy `SVG'
Patch20:        imagick-skip-test243.patch
# PATCH-FIX-OPENSUSE - skip test for ImageMagick >= 7.1.2 as it is broken since 7.1.2.36
Patch21:        imagick-skip-test151.patch
BuildRequires:  %{php_name}-devel >= 7.0.1
BuildRequires:  ImageMagick-devel >= 6.5.3.10
BuildRequires:  ghostscript-fonts-std
BuildRequires:  re2c
Requires:       php(api) = %{php_core_api}
Requires:       php(zend-abi) = %{php_zend_api}
Conflicts:      %{php_name}-gmagick
Provides:       php-%{pkg_name} = %{version}
Obsoletes:      php-%{pkg_name} < %{version}

%description
PHP extension to create, modify and obtain meta information of images using
the ImageMagick API.

%prep
%autosetup -n %{pkg_name}-%{version} -N
%autopatch -p1 -M 19
%if %{pkg_vcmp ImageMagick >= 7.1.2.15}
%patch -p1 -P 20
%endif
%if %{pkg_vcmp ImageMagick >= 7.1.2.36}
%patch -p1 -P 21
%endif

# fix script-without-shebang/spurious-executable-perm
chmod 0644 ChangeLog LICENSE

%build
export CFLAGS="%{optflags} -fvisibility=hidden"
%{__phpize}
%configure
%make_build

%check
%make_build PHP_EXECUTABLE=%{__php} NO_INTERACTION=1 test

%install
make install-modules INSTALL_ROOT=%{buildroot}
mkdir -p %{buildroot}%{php_cfgdir}
cat > %{buildroot}%{php_cfgdir}/%{pkg_name}.ini <<EOF
; comment out next line to disable %{pkg_name} extension in php
extension = %{pkg_name}.so
EOF

%files
%license LICENSE
%doc ChangeLog
%config(noreplace) %{php_cfgdir}/%{pkg_name}.ini
%{php_extdir}/%{pkg_name}.so

%changelog
