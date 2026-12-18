Format: 1.0
Source: gromox
Architecture: any
Version: 3.15
DEBTRANSFORM-RELEASE: 1
Maintainer: Gromox <dev@gromox.com>
Homepage: https://gromox.com
Standards-Version: 4.5.0
# libbfio is in the require list because libpff-dev is lacking it (bug)
Build-Depends:
 autoconf (>= 2.69),
 automake (>= 1:1.11) | automake1.11,
 autotools-dev,
 binutils (>= 2.20),
 debhelper-compat (= 13),
 devscripts,
 fakeroot,
 g++ (>= 12),
 gettext,
 libbfio-dev,
 libcrypt-dev,
 libcurl4-openssl-dev,
 libesedb-dev,
 libfmt-dev (>= 8),
 libhx-dev (>= 4.28),
 libicu-dev,
 libjsoncpp-dev (>= 1.4.0),
 libkrb5-dev,
 libldap2-dev,
 libmariadbclient-dev | libmysqlclient-dev | libmariadb-dev,
 libpam0g-dev,
 libolecf-dev,
 libpff-dev,
 libsqlite3-dev,
 libssl-dev,
 libtinyxml2-dev (>= 8),
 libtool (>= 2),
 libtool-bin (>= 2) | libtool (>= 2),
 libxml2-dev,
 libxxhash-dev,
 libzstd-dev,
 lsb-release,
 make,
 m4,
 openssl,
 php-dev (>= 7.0),
 pkg-config (>= 0.23),
 sed,
 systemd-dev | systemd,
 uuid-dev,
 wmime-dev (>= 1),
 zlib1g-dev,
 lintian
Files:
