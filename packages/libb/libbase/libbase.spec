#
# spec file for package libbase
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


Name:           libbase
Version:        1.1.6
Release:        0
Summary:        JFree Base Services
License:        LGPL-2.0-only
Group:          Development/Libraries/Java
URL:            http://reporting.pentaho.org/
Source:         http://downloads.sourceforge.net/jfreereport/%{name}-%{version}.zip
Source99:       libbase-rpmlintrc
#PATCH-FIX-UPSTREAM, fix some properties for build
Patch0:         libbase-1.1.6.build.patch
Patch1:         libbase-1.1.6-sourcetarget.patch
BuildRequires:  ant
BuildRequires:  ant-contrib >= 1.0b3
BuildRequires:  apache-commons-logging
BuildRequires:  java-devel >= 1.8
BuildRequires:  jpackage-utils
BuildRequires:  unzip
Requires:       apache-commons-logging
Requires:       java
Requires:       jpackage-utils
BuildRoot:      %{_tmppath}/%{name}-%{version}-build
BuildArch:      noarch
# Test dependencies only for distributions newer than Leap 15, so
# the older SLE and Leap 15 builds stay unchanged.
%if 0%{?suse_version} > 1500
BuildRequires:  ant-junit
BuildRequires:  hamcrest
BuildRequires:  junit
%endif

%description
LibBase is a library developed to provide base services like logging,
configuration and initialization to other libraries and applications. The
library is the root library for all Pentaho-Reporting projects.

%package javadoc
Summary:        Javadoc for %{name}
Group:          Documentation/HTML

%description javadoc
Javadoc for %{name}.

%prep
%setup -q -c
%patch -P 0 -p1 -b .build
%patch -P 1 -p1
mkdir -p lib
find . -name "*.jar" -exec rm -f {} \;
build-jar-repository -s -p lib commons-logging-api
%if 0%{?suse_version} > 1500
mkdir -p test-lib
build-jar-repository -s -p test-lib junit hamcrest
%endif
cd lib
ln -s %{_javadir}/ant ant-contrib

%build
ant jar javadoc

%install
mkdir -p %{buildroot}%{_javadir}
cp -p ./dist/%{name}-%{version}.jar %{buildroot}%{_javadir}/%{name}.jar

mkdir -p %{buildroot}%{_javadocdir}/%{name}
cp -rp bin/javadoc/docs/api %{buildroot}%{_javadocdir}/%{name}

%if 0%{?suse_version} > 1500
%check
ant -Djunit.haltonfailure=yes test
%endif

%files
%defattr(-,root,root)
%doc ChangeLog.txt licence-LGPL.txt README.txt
%{_javadir}/%{name}.jar

%files javadoc
%defattr(-,root,root)
%{_javadocdir}/%{name}

%changelog
