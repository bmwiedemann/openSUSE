#
# spec file for package man-pages-ja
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


Name:           man-pages-ja
Version:        20261216
Release:        0
Summary:        LDP Manual Pages (Japanese)
License:        Apache-2.0 AND BSD-3-Clause AND BSD-4-Clause AND GPL-2.0-only AND GPL-2.0-or-later AND GFDL-1.1-only AND GFDL-1.2-only AND GFDL-1.3-only
Group:          Documentation/Man
Summary(ja):    Linux 日本語マニュアルページ
URL:            https://linuxjm.sourceforge.io/#download
Source:         https://github.com/linux-jm/manual/releases/download/v%{version}/man-pages-ja-%{version}.tar.gz
# Some manpages are only shipped if the programs exist..
BuildRequires:  fdupes
Provides:       locale(man:ja)
BuildArch:      noarch

%description -l ja
このパッケージは linux のための日本語のマニュアルページを提供するものです。
日本語訳は英文より古い場合が多々ありますがご了承ください。

%description
These are the Japanese man pages of the Linux Documentation Project.
Note that they are normally older than the English versions.  For
reference, you should use the English versions.

%prep
%autosetup

%build

%install
mkdir -p %{buildroot}%{_mandir}/ja
# There are some duplicates.
# Adjust the following list of subdirectories
# so that the preferred versions of the man pages come
# last and thus overwrite the less good versions:
# especially:
# prefer LDP_man-pages over bind
# prefer LDP_man-pages over netkit
# prefer LDP_man-pages over ld.so
# prefer LDP_man-pages over shadow
# prefer GNU_coreutils over GNU_sh-utils
# prefer GNU_coreutils over GNU_textutils
# prefer GNU_coreutils over gnumaniak
# prefer GNU_coreutils over GNU_fileutils
# prefer man-db over man
# prefer util-linux over SysVinit
# prefer util-linux over shadow
# prefer util-linux over procps
# prefer util-linux over netkit
# prefer nfs-utils over SysVinit
# prefer nfs-utils over nfs-server
# prefer netkit over wu-ftpd
# prefer ypbind over ypbind-mt

#
# delete gnumaniak,GNU_fileutils,GNU_sh-utils,GNU_textutils (2026-04-14)
#
for dir in \
    GNU_autoconf \
    GNU_automake \
    GNU_bash \
    GNU_bc \
    GNU_binutils \
    GNU_bison \
    GNU_coreutils \
    GNU_cpio \
    GNU_dejagnu \
    GNU_diffutils \
    GNU_ed \
    GNU_findutils \
    GNU_gawk \
    GNU_gcc \
    GNU_gdb \
    GNU_gdbm \
    GNU_grep \
    GNU_groff \
    GNU_grub \
    GNU_gsl \
    GNU_gzip \
    GNU_indent \
    GNU_less \
    GNU_libtool \
    GNU_m4 \
    GNU_make \
    GNU_patch \
    GNU_rcs \
    GNU_screen \
    GNU_sed \
    GNU_sharutils \
    GNU_tar \
    GNU_texinfo \
    GNU_uucp \
    GNE_which \
    LDP_man-pages \
    SysVinit \
    acl \
    apmd \
    at \
    autofs \
    bind \
    bs \
    bsd-games \
    bsd-games-non-free \
    byacc \
    bzip2 \
    cdrecord \
    cron \
    cups \
    cvsup \
    dblatex \
    dhcp \
    dhcp2 \
    dhcpcd \
    dump \
    ebtables \
    e2compr-ancillary \
    e2fsprogs \
    ebtables \
    eject \
    expect \
    fetchmail \
    file \
    flex \
    fort77 \
    glibc-linuxthreads \
    hdparm \
    ipchains \
    ipchains-scripts \
    ipfwadm \
    iptables \
    itstool \
    kmod \
    ld.so \
    lids \
    lilo \
    lpr-linux \
    majordomo \
    man \
    man-db \
    meson \
    microcode_ctl \
    mirrordir \
    module-init-tools \
    modutils \
    mpg123 \
    ncftp \
    ncurses \
    net-tools \
    netatalk \
    netkit \
    nfs-server \
    nfs-utils \
    nginx \
    pciutils \
    pcmcia-cs \
    ppp \
    procinfo \
    procmail \
    procps \
    psmisc \
    qpdf \
    quota \
    rdate \
    reiserfsprogs \
    rp-pppoe \
    rpm \
    rssh \
    rsync \
    sendmail \
    setserial \
    shadow \
    subversion \
    sudo \
    sysklogd \
    sysstat \
    tcp_wrappers \
    tcpdump \
    tcsh \
    ucd-snmp \
    upower \
    util-linux \
    uudeview \
    vsftpd \
    wsdd \
    wu-ftpd \
    xinetd \
    xz \
    yp-tools \
    ypbind \
    ypbind-mt \
    ypserv
do
	for i in `find ./manual/$dir/ -regex ".*/man./.+\.."`
	do
	    SUB_DIR=`dirname $i`
	    SUB_DIR=${SUB_DIR##*/}
	    mkdir -p %{buildroot}%{_mandir}/ja/$SUB_DIR
	    install -m 644 $i %{buildroot}%{_mandir}/ja/$SUB_DIR
	done
done
cd %{buildroot}%{_mandir}/ja
for i in */* ; do
    if [ -e %{_mandir}/ja/$i ] || [ -e %{_mandir}/ja/$i.gz ] ; then
	echo %{_mandir}/ja/$i already exists. Deleting it.
        rm -f $i
    fi
done
%fdupes -s %{buildroot}/%{_prefix}

%files
%{_mandir}/ja
%doc README

%changelog
