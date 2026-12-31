#
# spec file for package freerdp2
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


%if 0%{?suse_version} > 1500 && 0%{?is_opensuse}
%global _with_ffmpeg 1
#global _with_openh264 1
%global _with_soxr 1
%global _with_lame 1
%else
%if 0%{?sle_version} >= 150200 && 0%{?is_opensuse}
%global _with_ffmpeg 1
%endif
%endif

# enable -DWITH_GSSAPI=ON again after #gh/FreeRDP/FreeRDP/4348 has been fixed
#global _with_gss 1

%define major_version 2
%define libfreerdp_package %{major_version}-%{major_version}

Name:           freerdp2
Version:        2.11.7
Release:        0
Summary:        Remote Desktop Viewer Client
License:        Apache-2.0
Group:          Productivity/Networking/Other
URL:            https://www.freerdp.com/
Source0:        https://github.com/FreeRDP/FreeRDP/releases/download/%{version}/freerdp-%{version}.tar.gz
Source1:        freerdp2-rpmlintrc
# PATCH-FIX-UPSTREAM https://github.com/FreeRDP/FreeRDP/pull/7476
Patch0:         0001-Make-H.264-codec-optional-during-runtime.patch
# PATCH-FIX-OPENSUSE -- Don't let 'cmake(WinPR)' require unneeded tools
Patch1:         0001-Don-t-add-winpr-cli-tools-to-exported-CMake-targets.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2024-32661.patch CVE-2024-32661 bsc#1223348 yu.daike@suse.com -- client NULL pointer dereference
Patch2:         freerdp-CVE-2024-32661.patch
# PATCH-FIX-UPSTREAM -- gcc 14 compat
Patch3:         0001-info-Fix-incompatible-pointer-type.patch
Patch4:         0002-redirection-Fix-incompatible-pointer-type.patch
Patch5:         0003-redirection-Fix-incompatible-pointer-type.patch
Patch6:         0004-X11-fix-pointer-integer-type-mismatch.patch
Patch7:         0005-client-wayland-fix-const-correctness.patch
Patch8:         0006-warnings-fix-Wincompatible-pointer-types.patch
Patch9:         0007-server-proxy-deactivate-capture-module.patch
# PATCH-FIX-UPSTREAM -- ffmpeg 7 compat
Patch10:        0001-Fix-build-with-ffmpeg-7.patch
# PATCH-FIX-UPSTREAM freerdp-3-macro.patch gh#FreeRDP/FreeRDP!10953 -- macros backport, needed for future backport from versions above 3.10
Patch11:        freerdp-3-macro.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-22852.patch bsc#1256718 yfjiang@suse.com -- free up old audio formats
Patch12:        freerdp-CVE-2026-22852.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-22854.patch bsc#1256720 yfjiang@suse.com -- fix constant type
Patch14:        freerdp-CVE-2026-22854.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-22855.patch bsc#1256721 yfjiang@suse.com -- add length validity checks
Patch15:        freerdp-CVE-2026-22855.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-22856.patch bsc#1256722 yfjiang@suse.com -- explicitly lock serial->IrpThreads
Patch16:        freerdp-CVE-2026-22856.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-22857.patch bsc#1256723 yfjiang@suse.com -- fix use after free
Patch17:        freerdp-CVE-2026-22857.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-22859.patch bsc#1256725 yfjiang@suse.com -- check interface indices before use
Patch18:        freerdp-CVE-2026-22859.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23530.patch bsc#1256940 yfjiang@suse.com -- [codec,planar] fix decoder length checks
Patch19:        freerdp-CVE-2026-23530.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23531.patch bsc#1256941 yfjiang@suse.com -- [codec,clear] fix missing length checks
Patch20:        freerdp-CVE-2026-23531.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23532.patch bsc#1256942 yfjiang@suse.com -- [gdi,gfx] properly clamp SurfaceToSurface
Patch21:        freerdp-CVE-2026-23532.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23533.patch bsc#1256943 yfjiang@suse.com -- [codec,clear] fix clear_resize_buffer checks
Patch22:        freerdp-CVE-2026-23533.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23534.patch bsc#1256944 yfjiang@suse.com -- [codec,clear] fix off by one length check
Patch23:        freerdp-CVE-2026-23534.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23732.patch bsc#1256945 yfjiang@suse.com -- [codec,color] add freerdp_glyph_convert_ex
Patch24:        freerdp-CVE-2026-23732.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23883.patch bsc#1256946 yfjiang@suse.com -- [client,x11] fix double free in case of invalid pointer
Patch25:        freerdp-CVE-2026-23883.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-23884.patch bsc#1256947 yfjiang@suse.com -- [cache,offscreen] invalidate bitmap before free
Patch26:        freerdp-CVE-2026-23884.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24491.patch bsc#1257981 mgorse@suse.com -- [channels,drdynvc] reset channel_callback before close
Patch27:        freerdp-CVE-2026-24491.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24675.patch bsc#1257982 mgorse@suse.com -- [channels,urbdrc] do not free MsConfig on failure
Patch28:        freerdp-CVE-2026-24675.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24676.patch bsc#1257983 mgorse@suse.com -- [channels,audin] reset audin->format
Patch29:        freerdp-CVE-2026-24676.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24679.patch bsc#1257986 mgorse@suse.com -- [channels,urbdrc] ensure InterfaceNumber is within range
Patch30:        freerdp-CVE-2026-24679.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24681.patch bsc#1257988 mgorse@suse.com -- [channels,urbdrc] cancel all usb transfers on channel close
Patch31:        freerdp-CVE-2026-24681.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24682.patch bsc#1257989 mgorse@suse.com -- [channels,audin] fix audin_server_recv_formats cleanup
Patch32:        freerdp-CVE-2026-24682.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24683.patch bsc#1257990 mgorse@suse.com -- [channels,ainput] lock context when updating listener
Patch33:        freerdp-CVE-2026-24683.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24684.patch bsc#1257991 mgorse@suse.com -- [channels,rdpsnd] terminate thread before free
Patch34:        freerdp-CVE-2026-24684.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-24684-2.patch bsc#1257991 mgorse@suse.com -- [channel,rdpsnd] only clean up thread before free
Patch35:        freerdp-CVE-2026-24684-2.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-26271.patch  bsc#1258979 yfjiang@suse.com -- fix buffer overread in FreeRDP Icon Processing
Patch36:        freerdp-CVE-2026-26271.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-26955.patch bsc#1258982 yfjiang@suse.com -- fix out-of-bounds write
Patch37:        freerdp-CVE-2026-26955.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-26965.patch bsc#1258985 yfjiang@suse.com -- fix out-of-bounds write
Patch38:        freerdp-CVE-2026-26965.patch
# PATCH-FIX-UPSTREAM freerdp-fix-use-nsc_process_message.patch bsc#1259653 bsc#1261848 yfjiang@suse.com -- correct usage of nsc_process_message
Patch39:        freerdp-fix-use-nsc_process_message.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-31806.patch bsc#1259653 yfjiang@suse.com -- fix improper validation of server messages
Patch40:        freerdp-CVE-2026-31806.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-31883_31885.patch bsc#1259679 bsc#1259686 bsc#1259680 yfjiang@suse.com -- fix array bounds check in IMA-ADPCM and MS-ADPCM audio decoders
Patch41:        freerdp-CVE-2026-31883_31885.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-25941.patch bsc#1258919 yfjiang@suse.com -- [channels,rdpgfx] check available stream length
Patch42:        freerdp-CVE-2026-25941.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-25942.patch bsc#1258920 yfjiang@suse.com -- [client,x11] stringfiy functions for RAILS
Patch43:        freerdp-CVE-2026-25942.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-25952_25953_25954.patch bsc#1258921, bsc#1258923, bsc#1258924 yfjiang@suse.com -- [client,x11] lock appWindow
Patch44:        freerdp-CVE-2026-25952_25953_25954.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-27951.patch bsc#1258939 yfjiang@suse.com -- [allocations] fix growth of preallocated buffers
Patch45:        freerdp-CVE-2026-27951.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-25997.patch bsc#1258977 yfjiang@suse.com -- [client,X11] fix clipboard update
Patch47:        freerdp-CVE-2026-25997.patch
# # PATCH-FIX-UPSTREAM freerdp-CVE-2026-26986.patch bsc#1258967 yfjiang@suse.com -- [client,x11] fix xf_rail_window_common cleanup
Patch49:        freerdp-CVE-2026-26986.patch
# # PATCH-FIX-UPSTREAM freerdp-CVE-2026-27015.patch bsc#1258987 yfjiang@suse.com -- [utils,smartcard] check stream length on padding
Patch50:        freerdp-CVE-2026-27015.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-29774.patch bsc#1259689 yfjiang@suse.com -- [codec,h264] validate rectangles before use
Patch51:        freerdp-CVE-2026-29774.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-29775.patch bsc#1259684 yfjiang@suse.com -- [cache,bitmap] overallocate bitmap cache
Patch52:        freerdp-CVE-2026-29775.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-29776.patch bsc#1259692 yfjiang@suse.com -- [core,orders] improve input validation
Patch53:        freerdp-CVE-2026-29776.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-31897.patch bsc#1259693 yfjiang@suse.com -- [codec,planar] add early length check to avoid oob read
Patch54:        freerdp-CVE-2026-31897.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-64624.patch bsc#1273124 mgorse@suse.com -- [client,common] deprecate cli parsing in RDP files.
Patch55:        freerdp-CVE-2026-64624.patch
# PATCH-FIX-UPSTREAM freerdp-winpr-crt-add-functions-to-test-string.patch bsc#1273248 mgorse@suse.com -- add functions to test strings.
Patch56:        freerdp-winpr-crt-add-functions-to-test-string.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67289.patch bsc#1273248 mgorse@suse.com -- [core,redirection] check redirection values for validity.
Patch57:        freerdp-CVE-2026-67289.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67289-2.patch bsc#1273248 mgorse@suse.com -- [core,redirection] relax checks.
Patch58:        freerdp-CVE-2026-67289-2.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67293.patch bsc#1273315 mgorse@suse.com -- [crypto,tls] restrict subdomain depth in case of wildcards.
Patch59:        freerdp-CVE-2026-67293.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67290.patch bsc#1273324 mgorse@suse.com -- [channels,tsmf] add missing length checks.
Patch60:        freerdp-CVE-2026-67290.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67291.patch bsc#1273326 mgorse@suse.com -- [cache,glyph] tighten bounds checks.
Patch61:        freerdp-CVE-2026-67291.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67299.patch bsc#1273409 mgorse@suse.com -- [core,message] fix update_message_WindowIcon.
Patch62:        freerdp-CVE-2026-67299.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-68580.patch bsc#1273410 mgorse@suse.com -- [channels,audin] limit FramesPerPacket.
Patch63:        freerdp-CVE-2026-68580.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-68580-2.patch bsc#1273410 mgorse@suse.com -- [channels,audin] tighten parameter checks.
Patch64:        freerdp-CVE-2026-68580-2.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67301.patch bsc#1273416 mgorse@suse.com -- [core,message] fix PolygonSC and PolygonCB async updates.
Patch65:        freerdp-CVE-2026-67301.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-67295.patch bsc#1273450 mgorse@suse.com -- [channels,drive] ensure paths always ends with separator.
Patch66:        freerdp-CVE-2026-67295.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55191.patch bsc#1276371 mgorse@suse.com -- [codec,h264] fix buffer bounds checks.
Patch67:        freerdp-CVE-2026-55191.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55192-1.patch bsc#1276334 mgorse@suse.com -- [codec,h264] ensure decoded frame size matches expectations.
Patch68:        freerdp-CVE-2026-55192-1.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55192-2.patch bsc#1276334 mgorse@suse.com -- [core,gateway] ensure buffer size for current write.
Patch69:        freerdp-CVE-2026-55192-2.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55192-3.patch bsc#1276334 mgorse@suse.com -- [core,gateway] rpc header max fragment size checks.
Patch70:        freerdp-CVE-2026-55192-3.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-63652.patch bsc#1276364 mgorse@suse.com -- [channels,rdpsnd] fix free of RdpsndServerContext::client_formats.
Patch71:        freerdp-CVE-2026-63652.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55193.patch bsc#1276372 mgorse@suse.com -- [core,gateway] rpc header max fragment size checks.
Patch72:        freerdp-CVE-2026-55193.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55194.patch bsc#1276373 mgorse@suse.com -- [core,gateway] ensure buffer size for current write.
Patch73:        freerdp-CVE-2026-55194.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55564.patch bsc#1276374 mgorse@suse.com -- [cache,glyph] tighten bounds checks.
Patch74:        freerdp-CVE-2026-55564.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-55648.patch bsc#1276375 mgorse@suse.com -- [codec,color] fix source bounds checks.
Patch75:        freerdp-CVE-2026-55648.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-63117.patch bsc#1276376 mgorse@suse.com -- [channels,rdpsnd] tighten server side format checks.
Patch76:        freerdp-CVE-2026-63117.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91960-1.patch bsc#1280965 mgorse@suse.com -- [core,gateway] limit websocket request size.
Patch77:        freerdp-CVE-2026-91960-1.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91960-2.patch bsc#1280965 mgorse@suse.com -- [winpr,utils] abort Stream_Capacity checks early.
Patch78:        freerdp-CVE-2026-91960-2.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91960-3.patch bsc#1280965 mgorse@suse.com -- [core,gateway] fix missing length check.
Patch79:        freerdp-CVE-2026-91960-3.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-85089.patch bsc#1278712 mgorse@suse.com -- [core,info] write zero to info data padding.
Patch80:        freerdp-CVE-2026-85089.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91946.patch bsc#1280877 mgorse@suse.com -- [winpr,utils] initialize wStream buffer with zero.
Patch81:        freerdp-CVE-2026-91946.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91947.patch bsc#1280878 mgorse@suse.com -- [core,server] lock dynamic channel list while parsing.
Patch82:        freerdp-CVE-2026-91947.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91953-1.patch bsc#1280887 bsc#1280959 mgorse@suse.com -- [core,nego] fix capacity checks.
Patch83:        freerdp-CVE-2026-91953-1.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91953-2.patch bsc#1280887 bsc#1280959 mgorse@suse.com -- [core,nego] fix leak in case of failure
Patch84:        freerdp-CVE-2026-91953-2.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91953-3.patch bsc#1280887 bsc#1280959 mgorse@suse.com -- [core,nego] fix resource leak.
Patch85:        freerdp-CVE-2026-91953-3.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91954.patch bsc#1280888 mgorse@suse.com -- [codec,nsc] add missing NULL check.
Patch86:        freerdp-CVE-2026-91954.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91956.patch bsc#1280891 mgorse@suse.com -- [channel,urbdrc] check func_get_ep_desc for validity.
Patch87:        freerdp-CVE-2026-91956.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-91963.patch bsc#1280961 mgorse@suse.com -- [urbdrc] Fix completion framing for transfer requests.
Patch88:        freerdp-CVE-2026-91963.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-109242.patch bsc#1285115 mgorse@suse.com -- [memory] prefer winpr_aligned_calloc.
Patch89:        freerdp-CVE-2026-109242.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-110837.patch bsc#1285661 mgorse@suse.com -- [codec,dsp] fix mp3 buffer use.
Patch90:        freerdp-CVE-2026-110837.patch
# PATCH-FIX-UPSTREAM freerdp-CVE-2026-111880.patch bsc#1286028 mgorse@suse.com -- [winpr,sspi] fix ntlm_computeMicValue input validation.
Patch91:        freerdp-CVE-2026-111880.patch

BuildRequires:  cmake >= 2.8
BuildRequires:  cups-devel
BuildRequires:  ed
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  libgsm-devel
BuildRequires:  libjpeg-devel
BuildRequires:  pkgconfig
BuildRequires:  xmlto
BuildRequires:  zlib-devel
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-plugins-base-1.0)
BuildRequires:  pkgconfig(icu-i18n)
%{?_with_gss:BuildRequires:  pkgconfig(krb5) >= 1.13}
%{?_with_lame:BuildRequires:  libmp3lame-devel}
BuildRequires:  pkgconfig(libpcsclite)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libusb-1.0)
%{?_with_openh264:BuildRequires:  libopenh264-devel}
BuildRequires:  pkgconfig(openssl)
%{?_with_soxr:BuildRequires:  pkgconfig(soxr)}
BuildRequires:  pkgconfig(zlib)
%{?_with_ffmpeg:
BuildRequires:  pkgconfig(libavcodec) >= 57.48.101
BuildRequires:  pkgconfig(libavutil)
}
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xdamage)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(xinerama)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbfile)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xrender)
BuildRequires:  pkgconfig(xtst)
BuildRequires:  pkgconfig(xv)
# force installation of latest library version
Requires:       libfreerdp%{libfreerdp_package} = %{version}-%{release}

%description
FreeRDP is a client-side implementation of the Remote Desktop Protocol (RDP)
following the Microsoft Open Specifications. This package provides the client
application.

%package server
Summary:        Remote Desktop Server
Group:          Productivity/Networking/Other

%description server
This package contains a server-side implementation which can export a desktop
via the Remote Desktop Protocol (RDP) following the Microsoft Open
Specifications.

%package proxy
Summary:        Remote Desktop Security and Monitorig Proxy Server
Group:          Productivity/Networking/Other

%description proxy
This package contains a proxy that allows to select specific features and
channels allowed for all connections passing through.
It allows monitoring of the running sessions.

%package -n libfreerdp%{libfreerdp_package}
Summary:        Remote Desktop Viewer client library
Group:          System/Libraries
Obsoletes:      libfreerdp < %{version}-%{release}
Provides:       libfreerdp = %{version}-%{release}
Obsoletes:      libfreerdp2 < %{version}-%{release}
Provides:       libfreerdp2 = %{version}-%{release}

%description -n libfreerdp%{libfreerdp_package}
FreeRDP is a client-side implementation of the Remote Desktop Protocol (RDP)
following the Microsoft Open Specifications. This package provides the shared
libraries used by the client.

%package devel
Summary:        Development Files for freerdp
Group:          Development/Libraries/C and C++
Requires:       libfreerdp%{libfreerdp_package} = %{version}-%{release}
Requires:       winpr2-devel = %{version}-%{release}

%description devel
This package contains development files necessary for developing applications
based on libfreerdp.

%package -n     libwinpr%{libfreerdp_package}
Summary:        Windows Portable Runtime
Group:          Productivity/Networking/Other
Obsoletes:      libwinpr2 < %{version}-%{release}
Provides:       libwinpr2 = %{version}-%{release}

%description -n libwinpr%{libfreerdp_package}
WinPR provides API compatibility for applications targeting non-Windows
environments. When on Windows, the original native API is being used instead of
the equivalent WinPR implementation, without having to modify the code using it.

%package -n winpr2-devel
Summary:        Windows Portable Runtime development files
Group:          Development/Languages/C and C++
Requires:       cmake >= 2.8
Requires:       libwinpr%{libfreerdp_package} = %{version}-%{release}
Obsoletes:      libwinpr2-devel < %{version}-%{release}
Provides:       libwinpr2-devel = %{version}-%{release}

%description -n winpr2-devel
This package contains header files for developing applications that
use the winpr and winpr-tools libraries.

%prep
%autosetup -p1 -n freerdp-%{version}

%build
if [ -z "$SOURCE_DATE_EPOCH" ]; then
find . -type f -name "*.c" -exec perl -i -pe 's{__(DATE|TIME)__}{""}g' "{}" "+"
fi

%cmake \
        -DCMAKE_INSTALL_PREFIX=%{_prefix} \
        -DCMAKE_INSTALL_LIBDIR=%{_lib} \
        -DCMAKE_BUILD_TYPE=RelWithDebInfo \
%if 0%{?suse_version} > 1500
        -DBUILD_TESTING=ON \
%endif
        -DCMAKE_EXE_LINKER_FLAGS="-pie" \
        -DWITH_ALSA=ON \
        -DWITH_CAIRO=ON \
        -DWITH_CUPS=ON \
        -DWITH_CHANNELS=ON -DBUILTIN_CHANNELS=OFF \
        -DWITH_PLUGIN_RPATH_ONLY=ON \
        -DWITH_CLIENT=ON \
        -DWITH_DIRECTFB=OFF \
        -DWITH_FFMPEG=%{?_with_ffmpeg:ON}%{?!_with_ffmpeg:OFF} \
        -DWITH_GSM=ON \
        -DWITH_GSSAPI=%{?_with_gss:ON}%{?!_with_gss:OFF} \
        -DWITH_GSTREAMER_1_0=ON -DWITH_GSTREAMER_0_10=OFF \
        -DWITH_ICU=ON \
        -DWITH_IPP=OFF \
        -DWITH_JPEG=ON \
        -DWITH_LAME=%{?_with_lame:ON}%{?!_with_lame:OFF} \
        -DWITH_MANPAGES=ON \
        -DWITH_OPENH264=%{?_with_openh264:ON}%{?!_with_openh264:OFF} \
        -DWITH_OPENSSL=ON \
        -DWITH_PCSC=ON \
        -DWITH_PULSE=ON \
        -DWITH_SERVER=ON \
        -DWITH_SERVER_INTERFACE=ON \
        -DWITH_SHADOW_X11=OFF \
        -DWITH_SHADOW_MAC=OFF \
        -DWITH_SOXR=%{?_with_soxr:ON}%{?!_with_soxr:OFF} \
        -DWITH_WAYLAND=OFF \
        -DWITH_X11=ON \
        -DWITH_XCURSOR=ON \
        -DWITH_XEXT=ON \
        -DWITH_XKBFILE=ON \
        -DWITH_XI=ON \
        -DWITH_XINERAMA=ON \
        -DWITH_XRENDER=ON \
        -DWITH_XTEST=ON \
        -DWITH_XV=ON \
        -DWITH_ZLIB=ON \
%ifarch x86_64
        -DWITH_SSE2=ON \
%else
        -DWITH_SSE2=OFF \
%endif
%ifarch armv7hl
        -DARM_FP_ABI=hard \
        -DWITH_NEON=OFF \
%endif
%ifarch armv7hnl
        -DARM_FP_ABI=hard \
        -DWITH_NEON=ON \
%endif
%ifarch armv5tel armv6l armv7l
        -DARM_FP_ABI=soft \
        -DWITH_NEON=OFF \
%endif
        -DCHANNEL_GEOMETRY=ON -DCHANNEL_GEOMETRY_CLIENT=ON \
        -DCHANNEL_URBDRC=ON \
        -DCHANNEL_URBDRC_CLIENT=ON

%make_build

%install
cd build
%make_install
%fdupes %{buildroot}%{_libdir}/cmake/

# Update names to not conflict with the ones from freerdp3
mv %{buildroot}%{_bindir}/xfreerdp %{buildroot}%{_bindir}/x%{name}
mv %{buildroot}%{_mandir}/man1/xfreerdp.1 %{buildroot}%{_mandir}/man1/x%{name}.1

mv %{buildroot}%{_bindir}/freerdp-shadow-cli %{buildroot}%{_bindir}/%{name}-shadow-cli
mv %{buildroot}%{_bindir}/winpr-hash %{buildroot}%{_bindir}/winpr2-hash
mv %{buildroot}%{_bindir}/winpr-makecert %{buildroot}%{_bindir}/winpr2-makecert
mv %{buildroot}%{_mandir}/man1/freerdp-shadow-cli.1 %{buildroot}%{_mandir}/man1/%{name}-shadow-cli.1
mv %{buildroot}%{_mandir}/man1/winpr-hash.1 %{buildroot}%{_mandir}/man1/winpr2-hash.1
mv %{buildroot}%{_mandir}/man1/winpr-makecert.1 %{buildroot}%{_mandir}/man1/winpr2-makecert.1
mv %{buildroot}%{_mandir}/man7/wlog.7 %{buildroot}%{_mandir}/man7/wlog2.7
mv %{buildroot}%{_bindir}/freerdp-proxy %{buildroot}%{_bindir}/%{name}-proxy

%if 0%{?suse_version} > 1500
%check
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}
# TestGdiBitBlt is an exhaustive, still unimplemented ROP matrix (it ends
# with "TODO Test not implemented"). It prints thousands of dumps and
# exceeds the CTest timeout, so run the rest of the suite without it.
cd build
ctest --output-on-failure --force-new-ctest-process %{?_smp_mflags} -E '^TestGdiBitBlt$'
%endif

%post   -n libfreerdp%{libfreerdp_package} -p /sbin/ldconfig
%postun -n libfreerdp%{libfreerdp_package} -p /sbin/ldconfig
%post -n libwinpr%{libfreerdp_package} -p /sbin/ldconfig
%postun -n libwinpr%{libfreerdp_package} -p /sbin/ldconfig

%files
%{_bindir}/x%{name}
%{_mandir}/man1/x%{name}.1%{?ext_man}

%files server
%{_bindir}/%{name}-shadow-cli
%{_bindir}/winpr2-hash
%{_bindir}/winpr2-makecert
%{_mandir}/man1/%{name}-shadow-cli.1%{?ext_man}
%{_mandir}/man1/winpr2-hash.1%{?ext_man}
%{_mandir}/man1/winpr2-makecert.1%{?ext_man}

%files proxy
%{_bindir}/%{name}-proxy

%files -n libfreerdp%{libfreerdp_package}
%license LICENSE
%{_libdir}/libfreerdp%{major_version}.so.*
%{_libdir}/libfreerdp-client%{major_version}.so.*
%{_libdir}/libfreerdp-shadow%{major_version}.so.*
%{_libdir}/libfreerdp-server%{major_version}.so.*
%{_libdir}/libfreerdp-shadow-subsystem%{major_version}.so.*
%dir %{_libdir}/freerdp%{major_version}
%{_libdir}/freerdp%{major_version}/*.so

%files devel
%{_libdir}/cmake/FreeRDP%{major_version}
%{_libdir}/cmake/FreeRDP-Client%{major_version}
%{_libdir}/cmake/FreeRDP-Server%{major_version}
%{_libdir}/cmake/FreeRDP-Shadow%{major_version}
%{_includedir}/freerdp%{major_version}
%{_libdir}/libfreerdp*.so
%{_libdir}/pkgconfig/freerdp%{major_version}.pc
%{_libdir}/pkgconfig/freerdp-client%{major_version}.pc
%{_libdir}/pkgconfig/freerdp-server%{major_version}.pc
%{_libdir}/pkgconfig/freerdp-shadow%{major_version}.pc

%files -n libwinpr%{libfreerdp_package}
%license LICENSE
%{_libdir}/libwinpr%{major_version}.so.*
%{_libdir}/libwinpr-tools%{major_version}.so.*
%{_mandir}/man7/wlog2.7%{?ext_man}

%files -n winpr2-devel
%{_libdir}/cmake/WinPR%{major_version}
%{_includedir}/winpr%{major_version}
%{_libdir}/libwinpr%{major_version}.so
%{_libdir}/libwinpr-tools%{major_version}.so
%{_libdir}/pkgconfig/winpr%{major_version}.pc
%{_libdir}/pkgconfig/winpr-tools%{major_version}.pc

%changelog
