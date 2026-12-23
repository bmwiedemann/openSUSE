#
# spec file for package ffmpeg-7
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


%define flavor @BUILD_FLAVOR@%nil

# Create proper conflicts to make sure we require all from one version
# p:   Conflict string, eg if you need them all for requires instead
#      Default value Conflicts:
# c:   copmare string ie "<" or ">=", must be defined
# v:   version string ie. "< 42.3.4" or ">= 15.0.2.1", must be defined
#
%define devel_conflicts(p:c:v:) \
%define preamble_string %{-p:%{-p*}}%{!-p:Conflicts:} \
%define comparator %{-c:%{-c*}}%{!-c:%{error:Comparator not defined}} \
%define conflicts_version %{-v:%{-v*}}%{!-v:%{error:Version not defined}} \
\
%preamble_string libavcodec-devel %comparator %conflicts_version \
%preamble_string libavdevice-devel %comparator %conflicts_version \
%preamble_string libavfilter-devel %comparator %conflicts_version \
%preamble_string libavformat-devel %comparator %conflicts_version \
%preamble_string libavutil-devel %comparator %conflicts_version \
%preamble_string libpostproc-devel %comparator %conflicts_version \
%preamble_string libswresample-devel %comparator %conflicts_version \
%preamble_string libswscale-devel %comparator %conflicts_version \
%nil

#
# Many programs only look for one decoder and implement no fallback to other
# drivers or codecs. For this reason, the decoder list is trimmed in
# BUILD_ORIG=0 so that no decoder with potential to initialization failure
# (mostly concerns HW accelerators) ever becomes first preference, even if that
# means completely throwing away an entire codec (group of decoders).
#
# By default, start with a disabled state
#
%bcond_with    amf_sdk
%bcond_with    amrwb
%bcond_with    cuda_sdk
%bcond_with    fdk_aac_dlopen
%bcond_with    opencore
%bcond_with    smbclient
%bcond_with    vvenc
%bcond_with    x264
%bcond_with    x265
%bcond_with    xvid

# Then we enable them one by one for various targets
#
%if 0%{?BUILD_ORIG}
%bcond_without amf_sdk
%bcond_without cuda_sdk
%endif

%if 0%{?suse_version} >= 1699
# TW has everything
#
%bcond_without amrwb
%bcond_without codec2
%bcond_without mysofa
%bcond_without opencore
%bcond_without rubberband
%bcond_without vidstab
%bcond_without vulkan
%bcond_without xvid
%elif 0%{?suse_version} >= 1600
# Leap 16 is missing xvid
#
%bcond_without amrwb
%bcond_without codec2
%bcond_without mysofa
%bcond_without opencore
%bcond_without rubberband
%bcond_without vidstab
%bcond_without vulkan
%else
# Even fewer things in Leap 15
#
%bcond_with codec2
%bcond_with mysofa
%bcond_with rubberband
%bcond_with vidstab
%bcond_with vulkan
%endif

Name:           ffmpeg-7

%define _major_version 7
%define _major_expected 8

Version:        7.1.5
Release:        0
Summary:        Set of libraries for working with various multimedia formats
License:        GPL-3.0-or-later
Group:          Productivity/Multimedia/Video/Editors and Convertors
#Git-Clone:     git://source.ffmpeg.org/ffmpeg
URL:            https://ffmpeg.org/
Source:         https://www.ffmpeg.org/releases/ffmpeg-%version.tar.xz
Source2:        https://www.ffmpeg.org/releases/ffmpeg-%version.tar.xz.asc
Source3:        ffmpeg-7-rpmlintrc
Source4:        enable_decoders
Source5:        enable_encoders
Source6:        ffmpeg-dlopen-headers.tar.xz
Source92:       ffmpeg_get_dlopen_headers.sh
Source98:       http://ffmpeg.org/ffmpeg-devel.asc#/ffmpeg-7.keyring
Source99:       baselibs.conf
Patch1:         ffmpeg-arm6l.diff
Patch2:         ffmpeg-new-coder-errors.diff
Patch3:         ffmpeg-codec-choice.diff
Patch4:         ffmpeg-4.2-dlopen-fdk_aac.patch
Patch5:         work-around-abi-break.patch
Patch6:         ffmpeg-chromium.patch
Patch7:         11013-avcodec-decode-clean-up-if-get_hw_frames_parameters-.patch
Patch8:         ffmpeg-7-CVE-2026-64835.patch
Patch9:         ffmpeg-7-CVE-2026-64832.patch
Patch10:        ffmpeg-7-CVE-2026-64830.patch
Patch11:        ffmpeg-7-CVE-2026-66038.patch
Patch12:        ffmpeg-7-CVE-2026-66039.patch
Patch13:        ffmpeg-7-CVE-2026-66041.patch
Patch14:        ffmpeg-7-CVE-2026-58049.patch
Patch15:        ffmpeg-7-CVE-2026-64833.patch
Patch16:        ffmpeg-7-CVE-2026-64834.patch
Patch17:        ffmpeg-7-CVE-2026-65703.patch
Patch18:        ffmpeg-7-CVE-2026-65704.patch
Patch19:        ffmpeg-7-CVE-2026-65705.patch
Patch20:        ffmpeg-7-CVE-2026-65706.patch
Patch21:        ffmpeg-7-CVE-2026-66036-shim01.patch
Patch22:        ffmpeg-7-CVE-2026-66036-shim02.patch
Patch23:        ffmpeg-7-CVE-2026-66036.patch
Patch24:        ffmpeg-7-CVE-2026-66037.patch
Patch25:        ffmpeg-7-CVE-2026-70628.patch
Patch26:        ffmpeg-7-CVE-2026-70629.patch
Patch27:        ffmpeg-7-CVE-2026-70630.patch
Patch28:        ffmpeg-7-CVE-2026-70631.patch
Patch29:        ffmpeg-7-CVE-2026-70632.patch
Patch30:        ffmpeg-7-CVE-2026-75141.patch
Patch31:        ffmpeg-7-CVE-2026-75142.patch
Patch32:        ffmpeg-7-CVE-2026-75143.patch
Patch33:        ffmpeg-7-CVE-2026-75144.patch
Patch34:        ffmpeg-7-CVE-2026-75146.patch
Patch35:        ffmpeg-7-CVE-2026-38345.patch
Patch36:        ffmpeg-7-CVE-2026-38350_part01_aca41d3.patch
Patch37:        ffmpeg-7-CVE-2026-38350_part02_c44d237.patch
Patch38:        fix-CVE-2026-65705.patch
Patch39:        fix-CVE-2026-90816-part01.patch
Patch40:        fix-CVE-2026-90816-part02.patch
Patch41:        fix-CVE-2026-90816-part03.patch
Patch42:        fix-CVE-2026-90816-part04.patch
Patch43:        fix-CVE-2026-125190.patch
Patch44:        fix-CVE-2026-137907.patch
Patch45:        fix-CVE-2026-125267-shim01-b6eb55c.patch
Patch46:        fix-CVE-2026-137905.patch
Patch47:        fix-CVE-2026-137906.patch
Patch48:        fix-CVE-2026-107695-part01-2c2ee14.patch
Patch49:        fix-CVE-2026-125178-shim01-4a40bf1.patch
Patch50:        fix-CVE-2026-107697.patch
Patch51:        fix-CVE-2026-107696-shim01-7ad4ccd.patch
Patch52:        fix-CVE-2026-75142.patch
Patch53:        fix-CVE-2026-125262-shim01-4d424dc.patch
Patch54:        fix-CVE-2026-125201.patch
Patch55:        fix-CVE-2026-125228.patch
Patch56:        fix-CVE-2026-125267-part01-21787ef.patch
Patch57:        fix-CVE-2026-107660.patch
Patch58:        fix-CVE-2026-125174.patch
Patch59:        fix-CVE-2026-125209.patch
Patch60:        fix-CVE-2026-125203.patch
Patch61:        fix-CVE-2026-125244.patch
Patch62:        fix-CVE-2026-125257-part01-81f0d4d.patch
Patch63:        fix-CVE-2026-125257-part02-e6d7316.patch
Patch64:        fix-CVE-2026-125257-part03-fd967d0.patch
Patch65:        fix-CVE-2026-125257-part04-92f1a21.patch
Patch66:        fix-CVE-2026-125257-part05-b4ab445.patch
Patch67:        fix-CVE-2026-125257-part06-3a3fbff.patch
Patch68:        fix-CVE-2026-125215-part01-c984b5d.patch
Patch69:        fix-CVE-2026-133519.patch
Patch70:        fix-CVE-2026-125192.patch
Patch71:        fix-CVE-2026-125206.patch
Patch72:        fix-CVE-2026-125188-part01-c24cab6.patch
Patch73:        fix-CVE-2026-125188-part02-8844e46.patch
Patch74:        fix-CVE-2026-125177.patch
Patch75:        fix-CVE-2026-125170.patch
Patch76:        fix-CVE-2026-125175-part01-e6f01bd.patch
Patch77:        fix-CVE-2026-125175-part02-5089b7f.patch
Patch78:        fix-CVE-2026-107677.patch
Patch79:        fix-CVE-2026-125178-part01-0e87021.patch
Patch80:        fix-CVE-2026-125182.patch
Patch81:        fix-CVE-2026-107676.patch
Patch82:        fix-CVE-2026-125176.patch
Patch83:        fix-CVE-2026-120246.patch
Patch84:        fix-CVE-2026-107696-part01-ae86b34.patch
Patch85:        fix-CVE-2026-125181-part01-db7516d.patch
Patch86:        fix-CVE-2026-125181-part02-9224a35.patch
Patch87:        fix-CVE-2026-135730.patch
Patch88:        fix-CVE-2026-135704.patch
Patch89:        fix-CVE-2026-135706.patch
Patch90:        fix-CVE-2026-135718.patch
Patch91:        fix-CVE-2026-135707.patch
Patch92:        fix-CVE-2026-135719.patch
Patch93:        fix-CVE-2026-120243.patch
Patch94:        fix-CVE-2026-120245-part01-fd67dc3.patch
Patch95:        fix-CVE-2026-120244.patch
Patch96:        fix-CVE-2026-125179.patch
Patch97:        fix-CVE-2026-120247.patch
Patch98:        fix-CVE-2026-135725.patch
Patch99:        fix-CVE-2026-135714.patch
Patch100:       fix-CVE-2026-135721.patch
Patch101:       fix-CVE-2026-135731.patch
Patch102:       fix-CVE-2026-135727.patch
Patch103:       fix-CVE-2026-135705.patch
Patch104:       fix-CVE-2026-135726.patch
Patch105:       fix-CVE-2026-135713.patch
Patch106:       fix-CVE-2026-135703.patch
Patch107:       fix-CVE-2026-135723.patch
Patch108:       fix-CVE-2026-135711.patch
Patch109:       fix-CVE-2026-135729.patch
Patch110:       fix-CVE-2026-135728-part01-d63ae50.patch
Patch111:       fix-CVE-2026-135728-part02-6fd6913.patch
Patch112:       fix-CVE-2026-120245-part02-b8771ff.patch
Patch113:       fix-CVE-2026-125247.patch
Patch114:       fix-CVE-2026-125259-shim01-81733b8.patch
Patch115:       fix-CVE-2026-135716.patch
Patch116:       fix-CVE-2026-135732.patch
Patch117:       fix-CVE-2026-135722.patch
Patch118:       fix-CVE-2026-135712.patch
Patch119:       fix-CVE-2026-135715.patch
Patch120:       fix-CVE-2026-135709-part01-29530a8.patch
Patch121:       fix-CVE-2026-135724.patch
Patch122:       fix-CVE-2026-107678-part01-b6019b4.patch
Patch123:       fix-CVE-2026-137909.patch
Patch124:       fix-CVE-2026-125204-shim01-bed4f56.patch
Patch125:       fix-CVE-2026-125171.patch
Patch126:       fix-CVE-2026-125181-part03-0c8a1aa.patch
Patch127:       fix-CVE-2026-107695-part02-755849a.patch
Patch128:       fix-CVE-2026-125246.patch
Patch129:       fix-CVE-2026-125253.patch
Patch130:       fix-CVE-2026-125227.patch
Patch131:       fix-CVE-2026-125265.patch
Patch132:       fix-CVE-2026-125255.patch
Patch133:       fix-CVE-2026-125262-shim02-564d016.patch
Patch134:       fix-CVE-2026-125262-part01-0514088.patch
Patch135:       fix-CVE-2026-137908.patch
Patch136:       fix-CVE-2026-125200.patch
Patch137:       fix-CVE-2026-125172.patch
Patch138:       fix-CVE-2026-125238.patch
Patch139:       fix-CVE-2026-125173-part01-0cb1848.patch
Patch140:       fix-CVE-2026-125259-part01-b950fbb.patch
Patch141:       fix-CVE-2026-125229-part01-a2d03d4.patch
Patch142:       fix-CVE-2026-125256.patch
Patch143:       fix-CVE-2026-125215-part02-ca442a3.patch
Patch144:       fix-CVE-2026-125071.patch
Patch145:       fix-CVE-2026-125070.patch
Patch146:       fix-CVE-2026-125069.patch
Patch147:       fix-CVE-2026-125068.patch
Patch148:       fix-CVE-2026-125067.patch
Patch149:       fix-CVE-2026-125066.patch
Patch150:       fix-CVE-2026-125065.patch
Patch151:       fix-CVE-2026-125064.patch
Patch152:       fix-CVE-2026-125230.patch
Patch153:       fix-CVE-2026-125225.patch
Patch154:       fix-CVE-2026-125264.patch
Patch155:       fix-CVE-2026-125186.patch
Patch156:       fix-CVE-2026-125205.patch
Patch157:       fix-CVE-2026-125221.patch
Patch158:       fix-CVE-2026-125183.patch
Patch159:       fix-CVE-2026-125185.patch
Patch160:       fix-CVE-2026-125251.patch
Patch161:       fix-CVE-2026-125254.patch
Patch162:       fix-CVE-2026-125073.patch
Patch163:       fix-CVE-2026-125072.patch
Patch164:       fix-CVE-2026-125184.patch
Patch165:       fix-CVE-2026-125101.patch
Patch166:       fix-CVE-2026-125261.patch
Patch167:       fix-CVE-2026-125250.patch
Patch168:       fix-CVE-2026-137910.patch
Patch169:       fix-CVE-2026-125216.patch
Patch170:       fix-CVE-2026-137911.patch
Patch171:       fix-CVE-2026-125191.patch
Patch172:       fix-CVE-2026-125204-part01-3cfcfe8.patch
Patch173:       fix-CVE-2026-125214.patch
Patch174:       fix-CVE-2026-125099.patch
Patch175:       fix-CVE-2026-125098.patch
Patch176:       fix-CVE-2026-125095.patch
Patch177:       fix-CVE-2026-125097.patch
Patch178:       fix-CVE-2026-125100.patch
Patch179:       fix-CVE-2026-125096-part01-e625e98.patch
Patch180:       fix-CVE-2026-125096-part02-fe52bd7.patch
Patch181:       fix-CVE-2026-125207.patch
Patch182:       fix-CVE-2026-125226.patch
Patch183:       fix-CVE-2026-125104.patch
Patch184:       fix-CVE-2026-125102.patch
Patch185:       fix-CVE-2026-125103.patch
Patch186:       fix-CVE-2026-125231.patch
Patch187:       fix-CVE-2026-125241.patch
Patch188:       fix-CVE-2026-125222.patch
Patch189:       fix-CVE-2026-125213.patch
Patch190:       fix-CVE-2026-125193.patch
Patch191:       fix-CVE-2026-125194.patch
Patch192:       fix-CVE-2026-125187.patch
Patch193:       fix-CVE-2026-125217.patch
Patch194:       fix-CVE-2026-125195.patch
Patch195:       fix-CVE-2026-125234.patch
Patch196:       fix-CVE-2026-125197.patch
Patch197:       fix-CVE-2026-125269.patch
Patch198:       fix-CVE-2026-125268.patch
Patch199:       fix-CVE-2026-125220.patch
Patch200:       fix-CVE-2026-125210.patch
Patch201:       fix-CVE-2026-125211.patch
Patch202:       fix-CVE-2026-125258.patch
Patch203:       fix-CVE-2026-125219.patch
Patch204:       fix-CVE-2026-125202.patch
Patch205:       fix-CVE-2026-125239.patch
Patch206:       fix-CVE-2026-125249.patch
Patch207:       fix-CVE-2026-125229-part02-da87ed1.patch
Patch208:       fix-CVE-2026-135743.patch
Patch209:       fix-CVE-2026-135742.patch
Patch210:       fix-CVE-2026-135739.patch
Patch211:       fix-CVE-2026-135736.patch
Patch212:       fix-CVE-2026-125173-part02-2272239.patch
Patch213:       fix-CVE-2026-135745.patch
Patch214:       fix-CVE-2026-135744.patch
Patch215:       fix-CVE-2026-135740.patch
Patch216:       fix-CVE-2026-135734.patch
Patch217:       fix-CVE-2026-135737.patch
Patch218:       fix-CVE-2026-135738.patch
Patch219:       fix-CVE-2026-135735.patch
Patch220:       fix-CVE-2026-135741.patch
Patch221:       fix-CVE-2026-135710.patch
Patch222:       fix-CVE-2025-71476.patch
Patch223:       fix-CVE-2026-125252-shim01-66e2e3e.patch
Patch224:       fix-CVE-2026-125252-shim02-b645e37.patch
Patch225:       fix-CVE-2026-125252-shim03-0be3806.patch
Patch226:       fix-CVE-2026-125252-shim04-c36a6a0.patch
Patch227:       fix-CVE-2026-125232-part01-95ee221.patch
Patch228:       fix-CVE-2026-125232-part02-dd3a3bf.patch
Patch229:       fix-CVE-2026-125232-part03-ce58c15.patch
Patch230:       fix-CVE-2026-125233.patch
Patch231:       fix-CVE-2026-38350.patch
Patch232:       fix-CVE-2026-107698-shim01-394a7ff.patch
Patch233:       fix-CVE-2026-107698-shim02-987d13d.patch
Patch234:       fix-CVE-2026-107698-part01-2326bc5.patch
Patch235:       fix-CVE-2026-38349.patch
Patch236:       fix-CVE-2026-125198.patch
Patch237:       fix-CVE-2026-107675.patch
Patch238:       fix-CVE-2026-135709-part02-a659cd8.patch
Patch239:       fix-CVE-2026-107678-part02-d143451.patch
Patch240:       fix-CVE-2026-107678-part03-71403a2.patch
Patch241:       fix-CVE-2026-125236.patch
Patch242:       fix-CVE-2026-125245.patch
Patch243:       fix-CVE-2026-125252-shim05-aba02c1.patch
Patch244:       fix-CVE-2026-125242-part01-eac2bed.patch
Patch245:       fix-CVE-2026-125242-part02-2c6cd80.patch
Patch246:       fix-CVE-2026-125252-part01-838c660.patch
Patch247:       fix-CVE-2026-125252-part02-4221a63.patch
Patch248:       fix-CVE-2026-125243.patch
Patch249:       fix-CVE-2026-125208.patch
Patch250:       fix-CVE-2026-125224.patch
Patch251:       fix-CVE-2026-135733.patch
Patch252:       vulkan-370.patch
BuildRequires:  ladspa-devel
BuildRequires:  libgsm-devel
BuildRequires:  nasm
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(aom) >= 1.0.0
BuildRequires:  pkgconfig(dav1d) >= 0.5.0
BuildRequires:  pkgconfig(ffnvcodec) >= 8.1.24.15
BuildRequires:  pkgconfig(fontconfig) >= 2.4.2
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fribidi) >= 0.19.0
BuildRequires:  pkgconfig(jack)
BuildRequires:  pkgconfig(libass) >= 0.11.0
BuildRequires:  pkgconfig(libavc1394)
BuildRequires:  pkgconfig(libbluray)
BuildRequires:  pkgconfig(libbs2b)
BuildRequires:  pkgconfig(libcdio)
BuildRequires:  pkgconfig(libcdio_paranoia)
BuildRequires:  pkgconfig(libdc1394-2)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libgme)
BuildRequires:  pkgconfig(libiec61883)
BuildRequires:  pkgconfig(libmp3lame) >= 3.98.3
BuildRequires:  pkgconfig(libopenjp2) >= 2.1.0
BuildRequires:  pkgconfig(libopenmpt) >= 0.2.6557
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libraw1394)
BuildRequires:  pkgconfig(libssh) >= 0.6.0
BuildRequires:  pkgconfig(libva) >= 0.35.0
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(libva-x11)
BuildRequires:  pkgconfig(libvmaf) >= 2.0.0
BuildRequires:  pkgconfig(libwebp) >= 0.4
BuildRequires:  pkgconfig(libwebpmux) >= 0.4.0
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libzmq) >= 4.2.1
BuildRequires:  pkgconfig(lilv-0)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(openh264)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(sdl2) >= 2.0.1
BuildRequires:  pkgconfig(soxr)
BuildRequires:  pkgconfig(speex)
BuildRequires:  pkgconfig(srt) >= 1.3.0
BuildRequires:  pkgconfig(theora) >= 1.1
BuildRequires:  pkgconfig(twolame) >= 0.3.10
BuildRequires:  pkgconfig(vdpau)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(vpx) >= 1.4.0
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-shape)
BuildRequires:  pkgconfig(xcb-shm)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(zimg) >= 2.7.0
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(zvbi-0.2) >= 0.2.28
%if %{with amf_sdk}
BuildRequires:  AMF-devel
%endif
%if %{with mysofa}
BuildRequires:  pkgconfig(libmysofa)
%endif
%if %{with codec2}
BuildRequires:  pkgconfig(codec2)
%endif
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150700
BuildRequires:  pkgconfig(libjxl) >= 0.7.0
BuildRequires:  pkgconfig(libjxl_threads) >= 0.7.0
BuildRequires:  pkgconfig(librist) >= 0.2.7
%endif
%if 0%{?suse_version} > 1500 || 0%{?sle_version} >= 150400
BuildRequires:  pkgconfig(rav1e) >= 0.5.0
%endif
%if %{with rubberband}
BuildRequires:  pkgconfig(rubberband) >= 1.8.1
%endif
%if %{with smbclient}
BuildRequires:  pkgconfig(smbclient)
%endif
%if %{with vidstab}
BuildRequires:  pkgconfig(vidstab) >= 0.98
%endif
%if %{with fdk_aac_dlopen}
BuildRequires:  pkgconfig(fdk-aac)
%endif
%if %{with xvid}
BuildRequires:  libxvidcore-devel
%endif
%if %{with opencore}
BuildRequires:  pkgconfig(opencore-amrnb)
%endif
%if %{with amrwb}
BuildRequires:  pkgconfig(vo-amrwbenc)
%endif
%if %{with vvenc}
BuildRequires:  vvenc-devel
%endif
%if %{with x264}
BuildRequires:  pkgconfig(x264)
%endif
%if %{with x265}
BuildRequires:  pkgconfig(x265)
%endif
%ifarch x86_64 %x86_64 aarch64
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150500
BuildRequires:  pkgconfig(SvtAv1Enc) >= 0.9.0
%endif
%endif
%if %{with vulkan}
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150600
BuildRequires:  pkgconfig(libplacebo) >= 6.292.0
%else
BuildRequires:  (pkgconfig(libplacebo) >= 4.192.0 with pkgconfig(libplacebo) < 6.292.0)
%endif
BuildRequires:  pkgconfig(shaderc) >= 2019.1
BuildRequires:  pkgconfig(vulkan) >= 1.3.255
%endif
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150500
%ifarch x86_64 %x86_64
BuildRequires:  pkgconfig(vpl) >= 2.6
%endif
%endif

Provides:       ffmpeg-tools = %version
Conflicts:      ffmpeg-tools
Provides:       ffmpeg = %version
Obsoletes:      ffmpeg < %version
Requires:       (libavcodec61 = %version-%release or ffmpeg-7-mini-libs = %version-%release)
Requires:       (libavdevice61 = %version-%release or ffmpeg-7-mini-libs = %version-%release)
Requires:       (libavfilter10 = %version-%release or ffmpeg-7-mini-libs = %version-%release)
Requires:       (libavformat61 = %version-%release or ffmpeg-7-mini-libs = %version-%release)
Requires:       (libavutil59 = %version-%release or ffmpeg-7-mini-libs = %version-%release)
Requires:       (libpostproc58 = %version-%release or ffmpeg-7-mini-libs = %version-%release)
Requires:       (libswresample5 = %version-%release or ffmpeg-7-mini-libs = %version-%release)
Requires:       (libswscale8 = %version-%release or ffmpeg-7-mini-libs = %version-%release)

%description
FFmpeg is a multimedia framework, able to decode, encode,
transcode, mux, demux, stream, filter and play several formats
that humans and machines have created.

This subpackage contains the command-line utilities.
%if !0%{?BUILD_ORIG}
This build of ffmpeg is limited in the number of codecs supported.
%endif

%package -n libavcodec61
Summary:        FFmpeg codec library
Group:          System/Libraries
Requires:       libavutil59 = %version-%release
Requires:       libswresample5 = %version-%release
%if 0%{?BUILD_ORIG}
Provides:       libavcodec-full = %version-%release
# This can be (and is) required by packages like vlc-codecs -
# do follow the shlib name to not get random lib providers
Provides:       libavcodec61(unrestricted)
%endif
# For mozillas
Provides:       libavcodec = %version-%release

%description -n libavcodec61
The libavcodec library provides a generic encoding/decoding framework
and contains multiple decoders and encoders for audio, video and
subtitle streams, and several bitstream filters.
%if !0%{?BUILD_ORIG}

This build of ffmpeg is limited in the number of codecs supported.
%endif

%package libavcodec-devel
Summary:        Development files for FFmpeg's codec library
Group:          Development/Libraries/C and C++
Provides:       libavcodec-devel = %version-%release
Obsoletes:      libavcodec-devel < %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libavcodec61 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavcodec-devel
The libavcodec library provides a generic encoding/decoding framework
and contains multiple decoders and encoders for audio, video and
subtitle streams, and several bitstream filters.

This subpackage contains the headers for FFmpeg libavcodec.

%package -n libavdevice61
Summary:        FFmpeg device library
Group:          System/Libraries
Requires:       libavcodec61 = %version-%release
Requires:       libavfilter10 = %version-%release
Requires:       libavformat61 = %version-%release
Requires:       libavutil59 = %version-%release

%description -n libavdevice61
The libavdevice library provides a generic framework for grabbing from
and rendering to many common multimedia input/output devices, and
supports several input and output devices, including Video4Linux2, VfW,
DShow, and ALSA.

%package libavdevice-devel
Summary:        Development files for FFmpeg's device library
Group:          Development/Libraries/C and C++
Provides:       ffmpeg-devel = %version-%release
Conflicts:      ffmpeg-devel
Provides:       libavdevice-devel = %version-%release
Obsoletes:      libavdevice-devel < %version-%release
Requires:       %name-libavcodec-devel = %version-%release
Requires:       %name-libavfilter-devel = %version-%release
Requires:       %name-libavformat-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       %name-libpostproc-devel = %version-%release
Requires:       %name-libswresample-devel = %version-%release
Requires:       %name-libswscale-devel = %version-%release
Requires:       libavdevice61 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavdevice-devel
The libavdevice library provides a generic framework for grabbing from
and rendering to many common multimedia input/output devices, and
supports several input and output devices, including Video4Linux2, VfW,
DShow, and ALSA.

This subpackage contains the headers for FFmpeg libavcodec.

%package -n libavfilter10
Summary:        FFmpeg audio and video filtering library
Group:          System/Libraries
Requires:       libavcodec61 = %version-%release
Requires:       libavformat61 = %version-%release
Requires:       libavutil59 = %version-%release
Requires:       libpostproc58 = %version-%release
Requires:       libswresample5 = %version-%release
Requires:       libswscale8 = %version-%release

%description -n libavfilter10
The libavfilter library provides a generic audio/video filtering
framework containing several filters, sources and sinks.

%package libavfilter-devel
Summary:        Development files for FFmpeg's audio/video filter library
Group:          Development/Libraries/C and C++
Provides:       libavfilter-devel = %version-%release
Obsoletes:      libavfilter-devel < %version-%release
Requires:       %name-libavcodec-devel = %version-%release
Requires:       %name-libavformat-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       %name-libpostproc-devel = %version-%release
Requires:       %name-libswresample-devel = %version-%release
Requires:       %name-libswscale-devel = %version-%release
Requires:       libavfilter10 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavfilter-devel
The libavfilter library provides a generic audio/video filtering
framework containing several filters, sources and sinks.

This subpackage contains the headers for FFmpeg libavfilter.

%package -n libavformat61
Summary:        FFmpeg's stream format library
Group:          System/Libraries
Requires:       libavcodec61 = %version-%release
Requires:       libavutil59 = %version-%release

%description -n libavformat61
The libavformat library provides a generic framework for multiplexing
and demultiplexing (muxing and demuxing) audio, video and subtitle
streams. It encompasses multiple muxers and demuxers for multimedia
container formats.
%if !0%{?BUILD_ORIG}

This build of ffmpeg is limited in the number of codecs supported.
%endif

%package libavformat-devel
Summary:        Development files for FFmpeg's stream format library
Group:          Development/Libraries/C and C++
Provides:       libavformat-devel = %version-%release
Obsoletes:      libavformat-devel < %version-%release
Requires:       %name-libavcodec-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       %name-libswresample-devel = %version-%release
Requires:       libavformat61 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavformat-devel
The libavformat library provides a generic framework for multiplexing
and demultiplexing (muxing and demuxing) audio, video and subtitle
streams. It encompasses multiple muxers and demuxers for multimedia
container formats.

This subpackage contains the headers for FFmpeg libavformat.

%package -n libavutil59
Summary:        FFmpeg's utility library
Group:          System/Libraries

%description -n libavutil59
The libavutil library is a utility library to aid portable multimedia
programming. It contains safe portable string functions, random
number generators, data structures, additional mathematics functions,
cryptography and multimedia related functionality (like enumerations
for pixel and sample formats).

%package libavutil-devel
Summary:        Development files for FFmpeg's utility library
Group:          Development/Libraries/C and C++
Provides:       libavutil-devel = %version-%release
Obsoletes:      libavutil-devel < %version-%release
Requires:       libavutil59 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavutil-devel
The libavutil library is a utility library to aid portable multimedia
programming. It contains safe portable string functions, random
number generators, data structures, additional mathematics functions,
cryptography and multimedia related functionality (like enumerations
for pixel and sample formats).

This subpackage contains the headers for FFmpeg libavutil.

%package -n libpostproc58
Summary:        FFmpeg post-processing library
Group:          System/Libraries
Requires:       libavutil59 = %version-%release

%description -n libpostproc58
A library with video postprocessing filters, such as deblocking and
deringing filters, noise reduction, automatic contrast and brightness
correction, linear/cubic interpolating deinterlacing.

%package libpostproc-devel
Summary:        Development files for the FFmpeg post-processing library
Group:          Development/Libraries/C and C++
Provides:       libpostproc-devel = %version-%release
Obsoletes:      libpostproc-devel < %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libpostproc58 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libpostproc-devel
A library with video postprocessing filters, such as deblocking and
deringing filters, noise reduction, automatic contrast and brightness
correction, linear/cubic interpolating deinterlacing.

This subpackage contains the headers for FFmpeg libpostproc.

%package -n libswresample5
Summary:        FFmpeg software resampling library
Group:          System/Libraries
Requires:       libavutil59 = %version-%release

%description -n libswresample5
The libswresample library performs audio conversion between different
sample rates, channel layout and channel formats.

%package libswresample-devel
Summary:        Development files for the FFmpeg software resampling library
Group:          Development/Libraries/C and C++
Provides:       libswresample-devel = %version-%release
Obsoletes:      libswresample-devel < %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libswresample5 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libswresample-devel
The libswresample library performs audio conversion between different
sample rates, channel layout and channel formats.

This subpackage contains the headers for FFmpeg libswresample.

%package -n libswscale8
Summary:        FFmpeg image scaling and colorspace/pixel conversion library
Group:          System/Libraries
Requires:       libavutil59 = %version-%release

%description -n libswscale8
The libswscale library performs image scaling and colorspace and
pixel format conversion operations.

%package libswscale-devel
Summary:        Development files for FFmpeg's image scaling and colorspace library
Group:          Development/Libraries/C and C++
Conflicts:      libswscale-devel
Provides:       libswscale-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libswscale8 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libswscale-devel
The libswscale library performs image scaling and colorspace and
pixel format conversion operations.

This subpackage contains the headers for FFmpeg libswscale.

%prep
%autosetup -p1 -a6 -n ffmpeg-%version

%build
%ifarch %ix86 %x86_64 %arm
%define _lto_cflags %nil
%endif
%if "%_lto_cflags" != ""
%global _lto_cflags %_lto_cflags -ffat-lto-objects
%endif
CFLAGS="%optflags" \
%if 0%{?suse_version} > 1500
%ifarch %ix86
%else
LDFLAGS="%_lto_cflags" \
%endif
%endif
./configure \
	--prefix="%_prefix" \
	--libdir="%_libdir" \
	--shlibdir="%_libdir" \
	--incdir="%_includedir/ffmpeg" \
	--extra-cflags="%optflags" \
	--optflags="%optflags" \
	--disable-htmlpages \
	--enable-pic \
	--disable-stripping \
	--enable-shared \
	--disable-static \
	--enable-gpl \
	--enable-version3 \
%if %{with smbclient}
	--enable-libsmbclient \
%endif
	--enable-openssl \
	--disable-gnutls \
	--enable-ladspa \
%if %{with vulkan}
	--enable-libshaderc \
	--enable-vulkan \
	--enable-libplacebo \
%endif
%if %{with amf}
        --enable-amf \
%endif
%if !%{with cuda_sdk}
	--disable-cuda-sdk \
%endif
	--enable-libaom \
	--enable-libass \
	--enable-libbluray \
	--enable-libbs2b \
	--enable-libcdio \
%if %{with codec2}
	--enable-libcodec2 \
%endif
	--enable-libdav1d \
	--enable-libdc1394 \
	--enable-libdrm \
	--enable-libfontconfig \
	--enable-libfreetype \
	--enable-libfribidi \
	--enable-libgsm \
	--enable-libiec61883 \
	--enable-libjack \
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150700
	--enable-libjxl \
	--enable-librist \
%endif
	--enable-libmp3lame \
%if %{with mysofa}
	--enable-libmysofa \
%endif
	--enable-libopenjpeg \
	--enable-libopenmpt \
	--enable-libopenh264 \
	--enable-libopus \
	--enable-libpulse \
%if 0%{?suse_version} > 1500 || 0%{?sle_version} >= 150400
	--enable-librav1e \
%endif
%if %{with rubberband}
	--enable-librubberband \
%endif
%ifarch x86_64 %x86_64 aarch64
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150500
	--enable-libsvtav1 \
%endif
%endif
	--enable-libsoxr \
	--enable-libspeex \
	--enable-libssh \
	--enable-libsrt \
	--enable-libtheora \
	--enable-libtwolame \
%if %{with vidstab}
	--enable-libvidstab \
%endif
	--enable-libvmaf \
	--enable-libvorbis \
	--enable-libvpx \
	--enable-libwebp \
	--enable-libxml2 \
	--enable-libzimg \
	--enable-libzmq \
	--enable-libzvbi \
%if 0%{?suse_version} > 1500
%ifarch %ix86
%else
	--enable-lto \
%endif
%endif
	--enable-lv2 \
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150500
%ifarch x86_64 %x86_64
	--enable-libvpl \
%endif
%endif
	--enable-vaapi \
	--enable-vdpau \
	--enable-version3 \
%if %{with fdk_aac_dlopen}
	--enable-libfdk-aac-dlopen \
	--enable-nonfree \
%endif
%if %{with opencore}
	--enable-libopencore-amrnb \
	--enable-libopencore-amrwb \
%endif
%if %{with amrwb}
	--enable-libvo-amrwbenc \
%endif
%if %{with vvenc}
	--enable-libvvenc \
%endif
%if %{with x264}
	--enable-libx264 \
%endif
%if %{with x265}
	--enable-libx265 \
%endif
%if %{with xvid}
	--enable-libxvid \
%endif
%if !0%{?BUILD_ORIG}
	--enable-muxers \
	--enable-demuxers \
	--disable-encoders \
	--disable-decoders \
	--disable-decoder=h264,hevc,vc1,prores_raw,vvc \
	--enable-encoder="$(perl -pe 's{^(\w*).*}{$1,}gs' <%_sourcedir/enable_encoders)" \
	--enable-decoder="$(perl -pe 's{^(\w*).*}{$1,}gs' <%_sourcedir/enable_decoders)" \
%endif
# ← continuation of backslashed line group [keep this line]

%if !0%{?BUILD_ORIG}
for i in H264 HEVC VC1 VVC; do
	grep -q "#define CONFIG_${i}_DECODER 0" config_components.h
done
%endif

cat config.h
%make_build
%global extratools aviocat cws2fws ffescape ffeval ffhash fourcc2pixfmt graph2dot ismindex pktdumper probetest qt-faststart seek_print sidxindex trasher
for i in %extratools; do
	%make_build "tools/$i"
done

%install
b="%buildroot"
%make_install install-man
rm -Rfv "$b/%_datadir/ffmpeg/examples"
for i in %extratools; do
	cp -av "tools/$i" "$b/%_bindir/"
done

%ldconfig_scriptlets -n libavcodec61
%ldconfig_scriptlets -n libavdevice61
%ldconfig_scriptlets -n libavfilter10
%ldconfig_scriptlets -n libavformat61
%ldconfig_scriptlets -n libavutil59
%ldconfig_scriptlets -n libpostproc58
%ldconfig_scriptlets -n libswresample5
%ldconfig_scriptlets -n libswscale8

%files
%doc Changelog CREDITS README.md
%_bindir/*
%_mandir/man1/ff*.1*
%_datadir/ffmpeg/

%files -n libavcodec61
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavcodec.so.*

%files -n libavdevice61
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavdevice.so.*

%files -n libavfilter10
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavfilter.so.*

%files -n libavformat61
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavformat.so.*

%files -n libavutil59
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavutil.so.*

%files -n libpostproc58
%license COPYING.GPLv2 LICENSE.md
%_libdir/libpostproc.so.*

%files -n libswresample5
%license COPYING.GPLv2 LICENSE.md
%_libdir/libswresample.so.*

%files -n libswscale8
%license COPYING.GPLv2 LICENSE.md
%_libdir/libswscale.so.*

%files libavcodec-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libavcodec/
%_libdir/libavcodec.so
%_libdir/pkgconfig/libavcodec.pc
%_mandir/man3/libavcodec.3*

%files libavdevice-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libavdevice/
%_libdir/libavdevice.so
%_libdir/pkgconfig/libavdevice.pc
%_mandir/man3/libavdevice.3*

%files libavfilter-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libavfilter/
%_libdir/libavfilter.so
%_libdir/pkgconfig/libavfilter.pc
%_mandir/man3/libavfilter.3*

%files libavformat-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libavformat/
%_libdir/libavformat.so
%_libdir/pkgconfig/libavformat.pc
%_mandir/man3/libavformat.3*

%files libavutil-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libavutil/
%_libdir/libavutil.so
%_libdir/pkgconfig/libavutil.pc
%_mandir/man3/libavutil.3*

%files libpostproc-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libpostproc/
%_libdir/libpostproc.so
%_libdir/pkgconfig/libpostproc.pc

%files libswresample-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libswresample/
%_libdir/libswresample.so
%_libdir/pkgconfig/libswresample.pc
%_mandir/man3/libswresample.3*

%files libswscale-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libswscale/
%_libdir/libswscale.so
%_libdir/pkgconfig/libswscale.pc
%_mandir/man3/libswscale.3*

%changelog
