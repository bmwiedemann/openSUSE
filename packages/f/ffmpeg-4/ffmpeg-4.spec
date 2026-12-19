#
# spec file for package ffmpeg-4
#
# Copyright (c) 2025 SUSE LLC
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


# Create proper conflicts to make sure we require all from one version
# p:   Conflict string, eg if you need them all for requires instead
#      Default value Conflicts:
# c:   copmare string ie "<" or ">=", must be defined
# v:   version string ie. "< 42.3.4" or ">= 15.0.2.1", must be defined
%define devel_conflicts(p:c:v:) \
%define preamble_string %{-p:%{-p*}}%{!-p:Conflicts:} \
%define comparator %{-c:%{-c*}}%{!-c:%{error:Comparator not defined}} \
%define conflicts_version %{-v:%{-v*}}%{!-v:%{error:Version not defined}} \
\
%preamble_string libavcodec-devel %comparator %conflicts_version \
%preamble_string libavdevice-devel %comparator %conflicts_version \
%preamble_string libavfilter-devel %comparator %conflicts_version \
%preamble_string libavformat-devel %comparator %conflicts_version \
%preamble_string libavresample-devel %comparator %conflicts_version \
%preamble_string libavutil-devel %comparator %conflicts_version \
%preamble_string libpostproc-devel %comparator %conflicts_version \
%preamble_string libswresample-devel %comparator %conflicts_version \
%preamble_string libswscale-devel %comparator %conflicts_version \
%preamble_string ffmpeg-private-devel %comparator %conflicts_version \
%nil

# nvcodec headers only present after leap15
%bcond_with nvcodec
%if 0%{?suse_version} >= 1500
%bcond_without nvcodec
%endif
%if 0%{?BUILD_ORIG}
%bcond_with    amrwb
%bcond_without cuda_sdk
%else
%bcond_with    cuda_sdk
%endif
%bcond_with    fdk_aac_dlopen
%bcond_with    librtmp
%bcond_with    opencore
%bcond_with    smbclient
%bcond_with    x264
%bcond_with    x265
%bcond_with    xvid

%if 0%{?suse_version} > 1600
%bcond_without libaom
%bcond_without mysofa
%bcond_without vidstab
%bcond_without srt
%bcond_without codec2
%bcond_without lv2
%bcond_without librav1e
%bcond_without rubberband
%bcond_without soxr
%bcond_without zmq
%bcond_without vulkan
%bcond_without amrwb
%bcond_without opencore
%bcond_without xvid
%else
%if 0%{?suse_version} > 1500
%bcond_without mysofa
%bcond_without vidstab
%bcond_without codec2
%bcond_without rubberband
%bcond_without vulkan
%bcond_without amrwb
%bcond_without opencore
%else
%bcond_with libaom
%bcond_with mysofa
%bcond_with vidstab
%bcond_with srt
%bcond_with codec2
%bcond_with lv2
%bcond_with librav1e
%bcond_with rubberband
%bcond_with soxr
%bcond_with zmq
%bcond_with vulkan
%endif
%endif

%if 0%{?suse_version} >= 1500
%bcond_without zimg
%bcond_without openmpt
%else
%bcond_with zimg
%bcond_with openmpt
%endif

%define _name ffmpeg
%define _major_version 4
%define _major_expected 5
Name:           ffmpeg-4
Version:        4.4.8
Release:        0
Summary:        Set of libraries for working with various multimedia formats
License:        GPL-3.0-or-later
Group:          Productivity/Multimedia/Video/Editors and Convertors
URL:            https://ffmpeg.org/

#Freshcode-URL: http://freshcode.club/projects/ffmpeg
#Git-Clone:     git://source.ffmpeg.org/ffmpeg
Source:         https://www.ffmpeg.org/releases/%_name-%version.tar.xz
Source2:        https://www.ffmpeg.org/releases/%_name-%version.tar.xz.asc
Source3:        ffmpeg-4-rpmlintrc
Source4:        enable_decoders
Source5:        enable_encoders
Source98:       http://ffmpeg.org/ffmpeg-devel.asc#/ffmpeg-4.keyring
Source99:       baselibs.conf
Patch1:         ffmpeg-arm6l.diff
Patch2:         ffmpeg-new-coder-errors.diff
Patch3:         ffmpeg-codec-choice.diff
Patch4:         ffmpeg-4.2-dlopen-fdk_aac.patch
Patch5:         soversion.patch
Patch9:         ffmpeg-4.4-CVE-2020-22046.patch
Patch10:        ffmpeg-chromium.patch
Patch11:        ffmpeg-libglslang-detection.patch
Patch14:        ffmpeg-glslang-cxx17.patch
Patch15:        0001-avutil-hwcontext-Don-t-assume-frames_uninit-is-reent.patch
Patch16:        0001-avcodec-libsvtav1-unbreak-build-with-latest-svtav1.patch
Patch22:        ffmpeg-c99.patch
Patch25:        ffmpeg-4-CVE-2024-12361.patch
Patch28:        ffmpeg-4-CVE-2025-25473.patch
Patch30:        ffmpeg-avcodec-libdav1d-don-t-repeatedly-parse-the-same-seq.patch
Patch32:        ffmpeg-4-CVE-2025-7700.patch
Patch33:        glslang16.patch
Patch35:        ffmpeg-4-CVE-2023-6601-shim01-6b1f68cc.patch
Patch36:        ffmpeg-4-CVE-2023-6601-shim02-954d16fa.patch
Patch37:        ffmpeg-4-CVE-2023-6601-shim03-a0cb5722.patch
Patch38:        ffmpeg-4-CVE-2023-6601-shim04-5b630743.patch
Patch39:        ffmpeg-4-CVE-2023-6601.patch
Patch40:        ffmpeg-4-CVE-2025-63757.patch
Patch41:        ffmpeg-4-CVE-2026-40962.patch
Patch42:        ffmpeg-4-CVE-2025-10256.patch
Patch43:        pcmbluray-bigendian.patch
Patch44:        ffmpeg-4-CVE-2026-64835.patch
Patch45:        ffmpeg-4-CVE-2026-64832.patch
Patch46:        ffmpeg-4-CVE-2026-64830.patch
Patch47:        ffmpeg-4-CVE-2026-66038.patch
Patch48:        ffmpeg-4-CVE-2026-66039.patch
Patch49:        ffmpeg-4-CVE-2026-58049.patch
Patch50:        ffmpeg-4-CVE-2026-64833.patch
Patch51:        ffmpeg-4-CVE-2026-64834.patch
Patch52:        ffmpeg-4-CVE-2026-65703.patch
Patch53:        ffmpeg-4-CVE-2026-65704.patch
Patch54:        ffmpeg-4-CVE-2026-65705-part01-30a5227.patch
Patch55:        ffmpeg-4-CVE-2026-65705-part02-24c322f.patch
Patch56:        ffmpeg-4-CVE-2026-65706.patch
Patch57:        ffmpeg-4-CVE-2026-66036-shim01-e3d0c71.patch
Patch58:        ffmpeg-4-CVE-2026-66036-part01-b3c7ebc.patch
Patch59:        ffmpeg-4-CVE-2026-66036-part02-ca9aa7e.patch
Patch60:        ffmpeg-4-CVE-2026-70628.patch
Patch61:        ffmpeg-4-CVE-2026-70629.patch
Patch62:        ffmpeg-4-CVE-2026-70630.patch
Patch63:        ffmpeg-4-CVE-2026-70631-part01-3c287af.patch
Patch64:        ffmpeg-4-CVE-2026-70631-part02-ad89cd9.patch
Patch65:        ffmpeg-4-CVE-2026-70632.patch
Patch66:        ffmpeg-4-CVE-2026-75141.patch
Patch67:        ffmpeg-4-CVE-2026-75142.patch
Patch68:        ffmpeg-4-CVE-2026-75143.patch
Patch69:        ffmpeg-4-CVE-2026-75144.patch
Patch70:        ffmpeg-4-CVE-2026-75146.patch
Patch71:        ffmpeg-4-CVE-2026-38345.patch
Patch72:        ffmpeg-4-CVE-2026-38350-part01-aca41d3.patch
Patch73:        ffmpeg-4-CVE-2026-38350-part02-c44d237.patch
Patch74:        fix-CVE-2024-36615-part01.patch
Patch75:        fix-CVE-2024-36615-part02.patch
Patch76:        fix-CVE-2026-90815-part01.patch
Patch77:        fix-CVE-2026-90815-part02.patch
Patch78:        fix-CVE-2026-90816-part01.patch
Patch79:        fix-CVE-2026-90816-part02.patch
Patch80:        fix-CVE-2026-90816-part03.patch
Patch81:        fix-CVE-2026-90816-part04.patch
Patch82:        fix-CVE-2026-137907.patch
Patch83:        fix-CVE-2026-107695.patch
Patch84:        fix-CVE-2026-125178-shim01-a75b3e4.patch
Patch85:        fix-CVE-2026-107697.patch
Patch86:        fix-CVE-2026-107696-shim01-b48692a.patch
Patch87:        fix-CVE-2026-75142.patch
Patch88:        fix-CVE-2026-125228.patch
Patch89:        fix-CVE-2026-107660.patch
Patch90:        fix-CVE-2026-125174.patch
Patch91:        fix-CVE-2026-125209.patch
Patch92:        fix-CVE-2026-125203.patch
Patch93:        fix-CVE-2026-125257-part01-5ae52a8.patch
Patch94:        fix-CVE-2026-125257-part02-f3bd018.patch
Patch95:        fix-CVE-2026-125257-part03-e370791.patch
Patch96:        fix-CVE-2026-125257-part04-e922bfa.patch
Patch97:        fix-CVE-2026-125257-part05-500e767.patch
Patch98:        fix-CVE-2026-125257-part06-31619f1.patch
Patch99:        fix-CVE-2026-125192.patch
Patch100:       fix-CVE-2026-125188-part01-21d47ed.patch
Patch101:       fix-CVE-2026-125188-part02-5ff8eb0.patch
Patch102:       fix-CVE-2026-125177.patch
Patch103:       fix-CVE-2026-125170.patch
Patch104:       fix-CVE-2026-125175-part01-489af5a.patch
Patch105:       fix-CVE-2026-107677.patch
Patch106:       fix-CVE-2026-125178-part01-0ee6193.patch
Patch107:       fix-CVE-2026-125182.patch
Patch108:       fix-CVE-2026-125176.patch
Patch109:       fix-CVE-2026-120246.patch
Patch110:       fix-CVE-2026-107696-part01-d2f0bc0.patch
Patch111:       fix-CVE-2026-125181-part01-ad8e1dd.patch
Patch112:       fix-CVE-2026-125181-part02-d125031.patch
Patch113:       fix-CVE-2026-135704.patch
Patch114:       fix-CVE-2026-135706.patch
Patch115:       fix-CVE-2026-135707.patch
Patch116:       fix-CVE-2026-135719.patch
Patch117:       fix-CVE-2026-120243.patch
Patch118:       fix-CVE-2026-120244.patch
Patch119:       fix-CVE-2026-125179.patch
Patch120:       fix-CVE-2026-120247.patch
Patch121:       fix-CVE-2026-135725.patch
Patch122:       fix-CVE-2026-135714.patch
Patch123:       fix-CVE-2026-135721.patch
Patch124:       fix-CVE-2026-135731.patch
Patch125:       fix-CVE-2026-135727.patch
Patch126:       fix-CVE-2026-135705.patch
Patch127:       fix-CVE-2026-135726.patch
Patch128:       fix-CVE-2026-135713.patch
Patch129:       fix-CVE-2026-135703.patch
Patch130:       fix-CVE-2026-135711.patch
Patch131:       fix-CVE-2026-135729.patch
Patch132:       fix-CVE-2026-135728-part01-01220d5.patch
Patch133:       fix-CVE-2026-135728-part02-65357ad.patch
Patch134:       fix-CVE-2026-120245-part01-ecd7439.patch
Patch135:       fix-CVE-2026-125247.patch
Patch136:       fix-CVE-2026-125259-shim01-6fd678d.patch
Patch137:       fix-CVE-2026-135716.patch
Patch138:       fix-CVE-2026-135732.patch
Patch139:       fix-CVE-2026-135722.patch
Patch140:       fix-CVE-2026-135712.patch
Patch141:       fix-CVE-2026-135709-part01-5e7b457.patch
Patch142:       fix-CVE-2026-107678-part01-b451296.patch
Patch143:       fix-CVE-2026-137909.patch
Patch144:       fix-CVE-2026-125204-shim01-304d6b7.patch
Patch145:       fix-CVE-2026-125171.patch
Patch146:       fix-CVE-2026-125181-part03-5b69aa4.patch
Patch147:       fix-CVE-2026-125246.patch
Patch148:       fix-CVE-2026-125253.patch
Patch149:       fix-CVE-2026-125227.patch
Patch150:       fix-CVE-2026-125265.patch
Patch151:       fix-CVE-2026-125255.patch
Patch152:       fix-CVE-2026-137908.patch
Patch153:       fix-CVE-2026-125259-part01-0bbeb29.patch
Patch154:       fix-CVE-2026-125229-part01-55b1ee6.patch
Patch155:       fix-CVE-2026-125071.patch
Patch156:       fix-CVE-2026-125070.patch
Patch157:       fix-CVE-2026-125069.patch
Patch158:       fix-CVE-2026-125068.patch
Patch159:       fix-CVE-2026-125067.patch
Patch160:       fix-CVE-2026-125066.patch
Patch161:       fix-CVE-2026-125065.patch
Patch162:       fix-CVE-2026-125064.patch
Patch163:       fix-CVE-2026-125230.patch
Patch164:       fix-CVE-2026-125225.patch
Patch165:       fix-CVE-2026-125205.patch
Patch166:       fix-CVE-2026-125073.patch
Patch167:       fix-CVE-2026-125072.patch
Patch168:       fix-CVE-2026-125184.patch
Patch169:       fix-CVE-2026-125101.patch
Patch170:       fix-CVE-2026-125261.patch
Patch171:       fix-CVE-2026-125250.patch
Patch172:       fix-CVE-2026-137910.patch
Patch173:       fix-CVE-2026-125216.patch
Patch174:       fix-CVE-2026-137911.patch
Patch175:       fix-CVE-2026-125191.patch
Patch176:       fix-CVE-2026-125204-part01-b007cf3.patch
Patch177:       fix-CVE-2026-125214.patch
Patch178:       fix-CVE-2026-125098.patch
Patch179:       fix-CVE-2026-125095.patch
Patch180:       fix-CVE-2026-125097.patch
Patch181:       fix-CVE-2026-125100.patch
Patch182:       fix-CVE-2026-125096-part01-879d959.patch
Patch183:       fix-CVE-2026-125096-part02-9345404.patch
Patch184:       fix-CVE-2026-125207.patch
Patch185:       fix-CVE-2026-125226.patch
Patch186:       fix-CVE-2026-125104.patch
Patch187:       fix-CVE-2026-125102.patch
Patch188:       fix-CVE-2026-125103.patch
Patch189:       fix-CVE-2026-125231.patch
Patch190:       fix-CVE-2026-125222.patch
Patch191:       fix-CVE-2026-125213.patch
Patch192:       fix-CVE-2026-125193.patch
Patch193:       fix-CVE-2026-125194.patch
Patch194:       fix-CVE-2026-125187.patch
Patch195:       fix-CVE-2026-125217.patch
Patch196:       fix-CVE-2026-125195.patch
Patch197:       fix-CVE-2026-125234.patch
Patch198:       fix-CVE-2026-125197.patch
Patch199:       fix-CVE-2026-125269.patch
Patch200:       fix-CVE-2026-125268.patch
Patch201:       fix-CVE-2026-125220.patch
Patch202:       fix-CVE-2026-125219.patch
Patch203:       fix-CVE-2026-125202.patch
Patch204:       fix-CVE-2026-125229-part02-9c9f1bb.patch
Patch205:       fix-CVE-2026-135743.patch
Patch206:       fix-CVE-2026-135742.patch
Patch207:       fix-CVE-2026-135736.patch
Patch208:       fix-CVE-2026-135745.patch
Patch209:       fix-CVE-2026-135744.patch
Patch210:       fix-CVE-2026-135740.patch
Patch211:       fix-CVE-2026-135734.patch
Patch212:       fix-CVE-2026-135737.patch
Patch213:       fix-CVE-2026-135738.patch
Patch214:       fix-CVE-2026-135735.patch
Patch215:       fix-CVE-2026-135741.patch
Patch216:       fix-CVE-2026-135710.patch
Patch217:       fix-CVE-2026-125221-shim01-4856c5b.patch
Patch218:       fix-CVE-2026-125241-part01-517f4b1.patch
Patch219:       fix-CVE-2026-125233-shim01-d084815.patch
Patch220:       fix-CVE-2026-125232-part01-d099b33.patch
Patch221:       fix-CVE-2026-125232-part02-3635e40.patch
Patch222:       fix-CVE-2026-125232-part03-da70baa.patch
Patch223:       fix-CVE-2026-125206.patch
Patch224:       fix-CVE-2026-125175-part02-6089378.patch
Patch225:       fix-CVE-2026-125233-part01-a1e21c3.patch
Patch226:       fix-CVE-2026-135730.patch
Patch227:       fix-CVE-2026-120245-part02-f36203b.patch
Patch228:       fix-CVE-2026-125190.patch
Patch229:       fix-CVE-2026-125221-part01-94572aa.patch
Patch230:       fix-CVE-2026-125239.patch
Patch231:       fix-CVE-2026-125241-part02-03a4aa9.patch
Patch232:       fix-CVE-2026-125252-shim01-8962e2b.patch
Patch233:       fix-CVE-2026-125252-shim02-2466009.patch
Patch234:       fix-CVE-2026-38350.patch
Patch235:       fix-CVE-2025-71476.patch
Patch236:       fix-CVE-2026-125252-shim03-66e2e3e.patch
Patch237:       fix-CVE-2026-125252-shim04-b645e37.patch
Patch238:       fix-CVE-2026-125252-shim05-0be3806.patch
Patch239:       fix-CVE-2026-125252-shim06-c36a6a0.patch
Patch240:       fix-CVE-2026-107698-shim01-394a7ff.patch
Patch241:       fix-CVE-2026-107698-shim02-987d13d.patch
Patch242:       fix-CVE-2026-107698-part01-2326bc5.patch
Patch243:       fix-CVE-2026-38349.patch
Patch244:       fix-CVE-2026-125198.patch
Patch245:       fix-CVE-2026-107675.patch
Patch246:       fix-CVE-2026-135709-part02-a659cd8.patch
Patch247:       fix-CVE-2026-107678-part02-d143451.patch
Patch248:       fix-CVE-2026-107678-part03-71403a2.patch
Patch249:       fix-CVE-2026-125245.patch
Patch250:       fix-CVE-2026-125252-shim07-aba02c1.patch
Patch251:       fix-CVE-2026-125242-part01-eac2bed.patch
Patch252:       fix-CVE-2026-125242-part02-2c6cd80.patch
Patch253:       fix-CVE-2026-125252-part01-838c660.patch
Patch254:       fix-CVE-2026-125252-part02-4221a63.patch
Patch255:       fix-CVE-2026-125243.patch
Patch256:       fix-CVE-2026-125208.patch
Patch257:       fix-CVE-2026-125241-part03-27f612b.patch
Patch258:       fix-CVE-2026-125224.patch
Patch259:       fix-CVE-2026-135733.patch
Patch260:       fix-CVE-2026-137076.patch
BuildRequires:  ladspa-devel
BuildRequires:  libgsm-devel
BuildRequires:  libmp3lame-devel
%if %{with mysofa}
BuildRequires:  libmysofa-devel
%endif
BuildRequires:  nasm
BuildRequires:  pkg-config
%ifarch x86_64
%if 0%{?suse_version} >= 1550
BuildRequires:  pkgconfig(SvtAv1Enc) >= 0.8.4
%endif
%endif
BuildRequires:  pkgconfig(alsa)
%if %{with libaom}
BuildRequires:  pkgconfig(aom)
%endif
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(celt) >= 0.11.0
%if %{with codec2}
BuildRequires:  pkgconfig(codec2)
%endif
%if 0%{?suse_version} > 1500 || 0%{?sle_version} >= 150200
BuildRequires:  pkgconfig(dav1d)
%endif
BuildRequires:  pkgconfig(enca)
BuildRequires:  pkgconfig(fontconfig) >= 2.4.2
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fribidi) >= 0.19.0
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(jack)
BuildRequires:  pkgconfig(libass)
BuildRequires:  pkgconfig(libbluray)
BuildRequires:  pkgconfig(libbs2b)
BuildRequires:  pkgconfig(libcdio)
BuildRequires:  pkgconfig(libcdio_paranoia)
BuildRequires:  pkgconfig(libdc1394-2)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libgme)
BuildRequires:  pkgconfig(libopenjp2) >= 2.1.0
%if %{with openmpt}
BuildRequires:  pkgconfig(libopenmpt)
%endif
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libraw1394)
BuildRequires:  pkgconfig(libssh)
BuildRequires:  pkgconfig(libv4l2)
BuildRequires:  pkgconfig(libva) >= 0.35.0
BuildRequires:  pkgconfig(libva-drm)
BuildRequires:  pkgconfig(libva-x11)
BuildRequires:  pkgconfig(libwebp) >= 0.4
BuildRequires:  pkgconfig(libxml-2.0)
%if %{with zmq}
BuildRequires:  pkgconfig(libzmq)
%endif
%if %{with lv2}
BuildRequires:  pkgconfig(lilv-0)
%endif
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(opus)
%if %{with librav1e}
BuildRequires:  pkgconfig(rav1e)
%endif
%if %{with rubberband}
BuildRequires:  pkgconfig(rubberband)
%endif
BuildRequires:  pkgconfig(sdl2)
%if %{with smbclient}
BuildRequires:  pkgconfig(smbclient)
%endif
%if %{with soxr}
BuildRequires:  pkgconfig(soxr)
%endif
BuildRequires:  pkgconfig(speex)
%if %{with srt}
BuildRequires:  pkgconfig(srt)
%endif
BuildRequires:  pkgconfig(theora) >= 1.1
BuildRequires:  pkgconfig(twolame)
BuildRequires:  pkgconfig(vdpau)
%if %{with vidstab}
BuildRequires:  pkgconfig(vidstab) >= 0.98
%endif
%if %{with vulkan}
BuildRequires:  c++_compiler
BuildRequires:  glslang-devel
BuildRequires:  pkgconfig(SPIRV-Tools)
BuildRequires:  pkgconfig(vulkan)
%endif
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(vpx) >= 1.4.0
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-render)
BuildRequires:  pkgconfig(xcb-shape)
BuildRequires:  pkgconfig(xcb-shm)
BuildRequires:  pkgconfig(xcb-xfixes)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xfixes)
%if %{with zimg}
BuildRequires:  pkgconfig(zimg)
%endif
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(zvbi-0.2) >= 0.2.28
%if %{with fdk_aac_dlopen}
BuildRequires:  pkgconfig(fdk-aac)
%endif
%if %{with librtmp}
BuildRequires:  pkgconfig(librtmp)
%endif
%if %{with nvcodec}
BuildRequires:  pkgconfig(ffnvcodec)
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
%if %{with x264}
BuildRequires:  pkgconfig(x264)
%endif
%if %{with x265}
BuildRequires:  pkgconfig(x265)
%endif
Provides:       ffmpeg-tools = %version
Conflicts:      ffmpeg-tools
Provides:       ffmpeg = %version
Obsoletes:      ffmpeg < %version
Requires:       libavcodec58_134 = %version-%release
Requires:       libavdevice58_13 = %version-%release
Requires:       libavfilter7_110 = %version-%release
Requires:       libavformat58_76 = %version-%release
Requires:       libavresample4_0 = %version-%release
Requires:       libavutil56_70 = %version-%release
Requires:       libpostproc55_9 = %version-%release
Requires:       libswresample3_9 = %version-%release
Requires:       libswscale5_9 = %version-%release

%description
FFmpeg is a multimedia framework, able to decode, encode,
transcode, mux, demux, stream, filter and play several formats
that humans and machines have created.
%if !0%{?BUILD_ORIG}

This build of ffmpeg is limited in the number of codecs supported.
%endif

%package -n libavcodec58_134
Summary:        FFmpeg codec library
Group:          System/Libraries
Requires:       libavutil56_70 = %version-%release
Requires:       libswresample3_9 = %version-%release
%if 0%{?BUILD_ORIG}
Provides:       libavcodec-full = %version-%release
# This can be (and is) required by packages like vlc-codecs -
# do follow the shlib name to not get random lib providers
Provides:       libavcodec58_134(unrestricted)
%endif
# For mozillas
Provides:       libavcodec = %version-%release

%description -n libavcodec58_134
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
Requires:       %name-libavresample-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libavcodec58_134 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavcodec-devel
The libavcodec library provides a generic encoding/decoding framework
and contains multiple decoders and encoders for audio, video and
subtitle streams, and several bitstream filters.

This subpackage contains the headers for FFmpeg libavcodec.

%package -n libavdevice58_13
Summary:        FFmpeg device library
Group:          System/Libraries
Requires:       libavcodec58_134 = %version-%release
Requires:       libavfilter7_110 = %version-%release
Requires:       libavformat58_76 = %version-%release
Requires:       libavutil56_70 = %version-%release

%description -n libavdevice58_13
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
Requires:       %name-libavresample-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       %name-libpostproc-devel = %version-%release
Requires:       %name-libswresample-devel = %version-%release
Requires:       %name-libswscale-devel = %version-%release
Requires:       libavdevice58_13 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavdevice-devel
The libavdevice library provides a generic framework for grabbing from
and rendering to many common multimedia input/output devices, and
supports several input and output devices, including Video4Linux2, VfW,
DShow, and ALSA.

This subpackage contains the headers for FFmpeg libavcodec.

%package -n libavfilter7_110
Summary:        FFmpeg audio and video filtering library
Group:          System/Libraries
Requires:       libavcodec58_134 = %version-%release
Requires:       libavformat58_76 = %version-%release
Requires:       libavresample4_0 = %version-%release
Requires:       libavutil56_70 = %version-%release
Requires:       libpostproc55_9 = %version-%release
Requires:       libswresample3_9 = %version-%release
Requires:       libswscale5_9 = %version-%release

%description -n libavfilter7_110
The libavfilter library provides a generic audio/video filtering
framework containing several filters, sources and sinks.

%package libavfilter-devel
Summary:        Development files for FFmpeg's audio/video filter library
Group:          Development/Libraries/C and C++
Provides:       libavfilter-devel = %version-%release
Obsoletes:      libavfilter-devel < %version-%release
Requires:       %name-libavcodec-devel = %version-%release
Requires:       %name-libavformat-devel = %version-%release
Requires:       %name-libavresample-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       %name-libpostproc-devel = %version-%release
Requires:       %name-libswresample-devel = %version-%release
Requires:       %name-libswscale-devel = %version-%release
Requires:       libavfilter7_110 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavfilter-devel
The libavfilter library provides a generic audio/video filtering
framework containing several filters, sources and sinks.

This subpackage contains the headers for FFmpeg libavfilter.

%package -n libavformat58_76
Summary:        FFmpeg's stream format library
Group:          System/Libraries
Requires:       libavcodec58_134 = %version-%release
Requires:       libavutil56_70 = %version-%release

%description -n libavformat58_76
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
Requires:       libavformat58_76 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavformat-devel
The libavformat library provides a generic framework for multiplexing
and demultiplexing (muxing and demuxing) audio, video and subtitle
streams. It encompasses multiple muxers and demuxers for multimedia
container formats.

This subpackage contains the headers for FFmpeg libavformat.

%package -n libavresample4_0
Summary:        FFmpeg alternate audio resampling library
Group:          System/Libraries
Requires:       libavutil56_70 = %version-%release
Obsoletes:      libavresample4 < %version-%release
Provides:       libavresample4 = %version-%release

%description -n libavresample4_0
An audio resampling library that is being provided for drop-in
compatibility with libav.

It is advised to use libswresample for new code.

%package libavresample-devel
Summary:        Development files for libavresample as present in FFmpeg
Group:          Development/Libraries/C and C++
Provides:       libavresample-devel = %version-%release
Obsoletes:      libavresample-devel < %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libavresample4_0 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavresample-devel
An audio resampling library that is being provided for drop-in
compatibility with libav.

It is advised to use libswresample for new code.

This subpackage contains the headers for FFmpeg's copy of libavresample.

%package -n libavutil56_70
Summary:        FFmpeg's utility library
Group:          System/Libraries

%description -n libavutil56_70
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
Requires:       libavutil56_70 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libavutil-devel
The libavutil library is a utility library to aid portable multimedia
programming. It contains safe portable string functions, random
number generators, data structures, additional mathematics functions,
cryptography and multimedia related functionality (like enumerations
for pixel and sample formats).

This subpackage contains the headers for FFmpeg libavutil.

%package -n libpostproc55_9
Summary:        FFmpeg post-processing library
Group:          System/Libraries
Requires:       libavutil56_70 = %version-%release

%description -n libpostproc55_9
A library with video postprocessing filters, such as deblocking and
deringing filters, noise reduction, automatic contrast and brightness
correction, linear/cubic interpolating deinterlacing.

%package libpostproc-devel
Summary:        Development files for the FFmpeg post-processing library
Group:          Development/Libraries/C and C++
Provides:       libpostproc-devel = %version-%release
Obsoletes:      libpostproc-devel < %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libpostproc55_9 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libpostproc-devel
A library with video postprocessing filters, such as deblocking and
deringing filters, noise reduction, automatic contrast and brightness
correction, linear/cubic interpolating deinterlacing.

This subpackage contains the headers for FFmpeg libpostproc.

%package -n libswresample3_9
Summary:        FFmpeg software resampling library
Group:          System/Libraries
Requires:       libavutil56_70 = %version-%release

%description -n libswresample3_9
The libswresample library performs audio conversion between different
sample rates, channel layout and channel formats.

%package libswresample-devel
Summary:        Development files for the FFmpeg software resampling library
Group:          Development/Libraries/C and C++
Provides:       libswresample-devel = %version-%release
Obsoletes:      libswresample-devel < %version-%release
Requires:       %name-libavutil-devel = %version-%release
Requires:       libswresample3_9 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libswresample-devel
The libswresample library performs audio conversion between different
sample rates, channel layout and channel formats.

This subpackage contains the headers for FFmpeg libswresample.

%package -n libswscale5_9
Summary:        FFmpeg image scaling and colorspace/pixel conversion library
Group:          System/Libraries
Requires:       libavutil56_70 = %version-%release

%description -n libswscale5_9
The libswscale library performs image scaling and colorspace and
pixel format conversion operations.

%package libswscale-devel
Summary:        Development files for FFmpeg's image scaling and colorspace library
Group:          Development/Libraries/C and C++
Provides:       libswscale-devel = %version-%release
Conflicts:      libswscale-devel
Requires:       %name-libavutil-devel = %version-%release
Requires:       libswscale5_9 = %version-%release
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description libswscale-devel
The libswscale library performs image scaling and colorspace and
pixel format conversion operations.

This subpackage contains the headers for FFmpeg libswscale.

%package private-devel
Summary:        Some FFmpeg private headers
Group:          Development/Libraries/C and C++
Requires:       %name-libavcodec-devel = %version-%release
Requires:       %name-libavformat-devel = %version-%release
Requires:       %name-libavutil-devel = %version-%release
Provides:       ffmpeg-private-devel = %version
Obsoletes:      ffmpeg-private-devel < %version
%devel_conflicts -c < -v %_major_version
%devel_conflicts -c >= -v %_major_expected

%description private-devel
FFmpeg is a multimedia framework, able to decode, encode,
transcode, mux, demux, stream, filter and play several formats
that humans and machines have created.

This package contains some private headers for libavformat, libavcodec and
libavutil which are needed by libav-tools to build. No other package apart
from libav should depend on these private headers which are expected to
break compatibility without any notice.

%prep
%autosetup -p1 -n %_name-%version

%build
%ifarch %ix86 %arm
%define _lto_cflags %nil
%endif
%if "%_lto_cflags" != ""
%global _lto_cflags %_lto_cflags -ffat-lto-objects
%endif
CFLAGS="%optflags" CXXFLAGS="%optflags" \
%if %suse_version > 1500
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
	--disable-openssl \
	--enable-avresample \
	--enable-gnutls \
	--enable-ladspa \
%if %{with vulkan}
	--enable-vulkan \
	--enable-libglslang \
%endif
%if ! %{with cuda_sdk}
	--disable-cuda-sdk \
%endif
%if %{with libaom}
	--enable-libaom \
%endif
	--enable-libass \
	--enable-libbluray \
	--enable-libbs2b \
	--enable-libcelt \
	--enable-libcdio \
%if %{with codec2}
	--enable-libcodec2 \
%endif
%if 0%{?suse_version} > 1500 || 0%{?sle_version} >= 150200
	--enable-libdav1d \
%endif
	--enable-libdc1394 \
	--enable-libdrm \
	--enable-libfontconfig \
	--enable-libfreetype \
	--enable-libfribidi \
	--enable-libgsm \
	--enable-libjack \
	--enable-libmp3lame \
%if %{with mysofa}
	--enable-libmysofa \
%endif
	--enable-libopenjpeg \
%if %{with openmpt}
	--enable-libopenmpt \
%endif
	--enable-libopus \
	--enable-libpulse \
%if %{with librav1e}
	--enable-librav1e \
%endif
%if %{with rubberband}
	--enable-librubberband \
%endif
%ifarch x86_64
%if 0%{?suse_version} >= 1550
	--enable-libsvtav1 \
%endif
%endif
%if %{with soxr}
	--enable-libsoxr \
%endif
	--enable-libspeex \
	--enable-libssh \
%if %{with srt}
	--enable-libsrt \
%endif
	--enable-libtheora \
	--enable-libtwolame \
%if %{with vidstab}
	--enable-libvidstab \
%endif
	--enable-libvorbis \
	--enable-libv4l2 \
	--enable-libvpx \
	--enable-libwebp \
	--enable-libxml2 \
%if %{with zimg}
	--enable-libzimg \
%endif
%if %{with zmq}
	--enable-libzmq \
%endif
	--enable-libzvbi \
%if 0%{?suse_version} > 1500
%ifarch %ix86
%else
  --enable-lto \
%endif
%endif
%if %{with lv2}
	--enable-lv2 \
%endif
%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150200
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
%if %{with x264}
	--enable-libx264 \
%endif
%if %{with x265}
	--enable-libx265 \
%endif
%if %{with librtmp}
	--enable-librtmp \
%endif
%if %{with xvid}
	--enable-libxvid \
%endif
%if !0%{?BUILD_ORIG}
	--enable-muxers \
	--enable-demuxers \
	--disable-encoders \
	--disable-decoders \
	--disable-decoder=h264,hevc,vc1 \
	--enable-encoder="$(perl -pe 's{^(\w*).*}{$1,}gs' <%_sourcedir/enable_encoders)" \
	--enable-decoder="$(perl -pe 's{^(\w*).*}{$1,}gs' <%_sourcedir/enable_decoders)" \

for i in H264 HEVC VC1; do
	grep -q "#define CONFIG_${i}_DECODER 0" config.h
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
rm -Rf "$b/%_datadir/ffmpeg/examples"
for i in %extratools; do
	cp -a "tools/$i" "$b/%_bindir/"
done

# Install private headers required by libav-tools
for i in libavformat/options_table.h libavformat/os_support.h \
  libavformat/internal.h libavcodec/options_table.h libavutil/libm.h \
  libavutil/internal.h libavutil/colorspace.h libavutil/timer.h \
  libavutil/x86/emms.h libavutil/aarch64/timer.h libavutil/arm/timer.h \
  libavutil/bfin/timer.h libavutil/ppc/timer.h libavutil/x86/timer.h; do
	mkdir -p "$b/%_includedir/ffmpeg/private/"`dirname $i`
	cp -a $i "$b/%_includedir/ffmpeg/private/$i"
done

%ldconfig_scriptlets -n libavcodec58_134
%ldconfig_scriptlets -n libavdevice58_13
%ldconfig_scriptlets -n libavfilter7_110
%ldconfig_scriptlets -n libavformat58_76
%ldconfig_scriptlets -n libavresample4_0
%ldconfig_scriptlets -n libavutil56_70
%ldconfig_scriptlets -n libpostproc55_9
%ldconfig_scriptlets -n libswresample3_9
%ldconfig_scriptlets -n libswscale5_9

%files
%doc Changelog CREDITS README.md
%_bindir/aviocat
%_bindir/cws2fws
%_bindir/ffescape
%_bindir/ffeval
%_bindir/ffhash
%_bindir/ffmpeg
%_bindir/ffplay
%_bindir/ffprobe
%_bindir/fourcc2pixfmt
%_bindir/graph2dot
%_bindir/ismindex
%_bindir/pktdumper
%_bindir/probetest
%_bindir/qt-faststart
%_bindir/seek_print
%_bindir/sidxindex
%_bindir/trasher
%_mandir/man1/ff*.1*
%_datadir/ffmpeg/
%_libdir/libavcodec.so.58
%_libdir/libavdevice.so.58
%_libdir/libavfilter.so.7
%_libdir/libavformat.so.58
%_libdir/libavresample.so.4
%_libdir/libavutil.so.56
%_libdir/libpostproc.so.55
%_libdir/libswresample.so.3
%_libdir/libswscale.so.5

%files -n libavcodec58_134
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavcodec.so.58.134*

%files -n libavdevice58_13
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavdevice.so.58.13*

%files -n libavfilter7_110
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavfilter.so.7.110*

%files -n libavformat58_76
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavformat.so.58.76*

%files -n libavresample4_0
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavresample.so.4.0*

%files -n libavutil56_70
%license COPYING.GPLv2 LICENSE.md
%_libdir/libavutil.so.56.70*

%files -n libpostproc55_9
%license COPYING.GPLv2 LICENSE.md
%_libdir/libpostproc.so.55.9*

%files -n libswresample3_9
%license COPYING.GPLv2 LICENSE.md
%_libdir/libswresample.so.3.9*

%files -n libswscale5_9
%license COPYING.GPLv2 LICENSE.md
%_libdir/libswscale.so.5.9*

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

%files libavresample-devel
%dir %_includedir/ffmpeg/
%_includedir/ffmpeg/libavresample/
%_libdir/libavresample.so
%_libdir/pkgconfig/libavresample.pc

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

%files private-devel
%_includedir/ffmpeg/private/

%changelog
