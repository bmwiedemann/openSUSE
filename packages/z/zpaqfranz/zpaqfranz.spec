#
# spec file for package zpaqfranz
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


Name:           zpaqfranz
Version:        66.8
Release:        0
Summary:        A journaling, incremental, deduplicating archiver
# Legal-Review-Notice: zpaqfranz is a single-translation-unit program that
# embeds a large amount of third-party code. Upstream enumerates every piece
# in the "Credits and copyrights and licenses" block of zpaqfranz.cpp
#  - 34 entries, numbered 0 to 33; the tag below is the union of that
#    block, electing the permissive side of the three dual-licensed pieces.
#  - zpaqfranz itself and libdivsufsort, Embedded Artistry, nilsimsa, zsfx
#    and ascii-art: MIT (LICENSE is the MIT text),
#  - zpaq, libtomcrypt AES, salsa20, unzpaq206, the encode.su modifications,
#    Whirlpool, SHA-Intrinsics and the man page: public domain,
#  - Crc32, hash-library (MD5/SHA-3) and crc32c: Zlib,
#  - wyhash: Unlicense,
#  - xxHash: BSD-2-Clause,
#  - HighwayHash: Apache-2.0, and BLAKE3 is "CC0-1.0 OR Apache-2.0" - we
#    elect Apache-2.0, which is already required by HighwayHash, so no
#    CC0-1.0 obligation is taken on,
#  - the libtomcrypt AES is "public domain OR WTFPL" - we elect public domain.
#  - Entry 17 (Twofish by Niels Ferguson, Ferguson-Twofish) was removed
#    upstream in 65.20, so it is no longer part of this tag.
#  - zstd 1.6.0 (entry 28), the -m8 backend: BSD-3-Clause.
#  - postami 0.3.0 / zippami (entry 29), the "work email" SMTP client and the
#    "work zip" writer: MIT, the licence of the rest of this file.
#  - mbedTLS 3.6.8 (entry 30), the amalgamation inside that client:
#    "Apache-2.0 OR GPL-2.0-or-later" - we elect Apache-2.0, already required
#    by HighwayHash. The block sits inside the only #ifndef NOEMAIL block, and
#    NOEMAIL is not defined below, so it is compiled and linked in. 65.7 also
#    added entries 29 and 30 to the credits block, so upstream now lists what
#    it previously shipped unlisted; both are licences this tag already
#    carries, so neither adds a new term.
#  - Monocypher 4.0.2 (entry 31), franzsodium engine: BSD-2-Clause
#    OR CC0-1.0, we elect BSD-2-Clause (already via xxHash).
#  - Komla strong JPEG mode (entry 32), ported C++98 with its zstd-compressed
#    priors: MIT, the licence of the rest of this file, so the tag is unchanged.
#  - franzwireguard (entry 33), the built-in -wireguard client: lwIP and
#    wireguard-lwip, both BSD-3-Clause, already in the tag via zstd.
# The bundled curl.h is licensed under the curl licence, but only the header
# is present: libcurl and libssh are dlopened at run time and no curl or
# libssh code is linked into the binary, so it is not part of this tag.
# libsodium is likewise dlopened, and only from inside #ifdef ZPAQFULL, which
# is not defined below.
# The Sha1Opt.asm / 7zAsm.asm public-domain code (entry 5) is Windows-only
# and never compiled here.
# Entries 25 (libfuse, LGPL) and 26 (WinFsp, GPL-3.0 with a FLOSS exception)
# belong to the "mount" command, which exists only under -DZPAQMOUNT.
# That is not defined below, so no FUSE code is compiled and neither entry
# is part of this tag.
# Entries 22 (LZ4) and 27 (LZAV) are stubs marked "Removed (65.5d: -m6 LZ4 /
# -m7 LZAV dropped)"; neither library has a single symbol left in the source,
# so neither contributes a licence (and LZ4's BSD-2-Clause survives in this
# tag only through xxHash, entry 14).
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND MIT AND LicenseRef-SUSE-Public-Domain AND Zlib AND Unlicense
URL:            https://github.com/fcorbelli/zpaqfranz
Source0:        https://github.com/fcorbelli/zpaqfranz/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
# Source-Binary-Exception: */AUTOTEST/sha256.7z -- test-data: upstream self-test fixture archive, only read by 'autotest -all' in %%check
# Source-Binary-Exception: */ZSFX/build/*.exe -- other-platform: Windows SFX build tools, not used by the Linux build
# PATCH-FIX-UPSTREAM fix-CVE-2026-50581.patch mbedtls f595df4569c1a1650ad9d077e2f2e819e9f1dddb bc250f0bbaf6a92f85a87eefd27c2a664f45da4a
Patch0:         fix-CVE-2026-50581.patch
BuildRequires:  gcc-c++
# libcurl and libssh are dlopened by name at run time for the URL and SFTP
# features; the binary does not link them, so these stay weak dependencies.
Recommends:     libcurl4
Recommends:     libssh4
# Third-party code bundled into the single zpaqfranz.cpp translation unit.
Provides:       bundled(blake3)
Provides:       bundled(highwayhash)
Provides:       bundled(libdivsufsort-lite) = 2.00
Provides:       bundled(mbedtls) = 3.6.8
Provides:       bundled(monocypher) = 4.0.2
Provides:       bundled(xxhash)
Provides:       bundled(zstd) = 1.6.0

%description
Swiss army knife for backup and disaster recovery, like 7z or RAR on
steroids,with deduplicated "snapshots" (versions). Conceptually similar to Mac
time machine, but much more efficiently.

%prep
%autosetup -p1
# Upstream ships these two with CRLF line endings, which rpmlint rejects.
sed -i 's/\r$//' CHANGELOG.md COPYING

%build
%{set_build_flags}
# Upstream's Makefile does not know about s390x and strips the executable, so
# the single translation unit is compiled directly.
g++ $CXXFLAGS $LDFLAGS \
    -Dunix \
    -DIPV6 \
%ifarch %{ix86}
    -DHWSHA2 \
%else
    -DNOJIT \
%endif
%ifarch s390x
    -DBIG \
%else
    -DSFTP \
%endif
    zpaqfranz.cpp -o zpaqfranz -pthread -ldl -lm

%install
install -Dpm 0755 zpaqfranz %{buildroot}%{_bindir}/%{name}
install -Dpm 0644 man/%{name}.1 %{buildroot}%{_mandir}/man1/%{name}.1

%check
# Upstream's built-in self test, then a create/verify round trip. Both run
# against the build directory copy, which is still unstripped - upstream notes
# that stripping the binary loses the autotest capability. -all is upstream's
# own test target (Makefile and every CI job), not the hobbled subset the
# binary runs by default.
./zpaqfranz autotest -all
./zpaqfranz a test.zpaq LICENSE
./zpaqfranz v test.zpaq

%files
%doc CHANGELOG.md README.md PRIVACY.md
%license LICENSE COPYING
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1%{?ext_man}

%changelog
