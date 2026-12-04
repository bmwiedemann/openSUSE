#
# spec file for package perl-Net-Server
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


%define cpan_name Net-Server
Name:           perl-Net-Server
Version:        2.18.0
Release:        0
# 2.018 -> normalize -> 2.18.0
%define cpan_version 2.018
License:        Artistic-1.0 OR GPL-1.0-or-later
Summary:        Extensible Perl internet server
URL:            https://metacpan.org/release/%{cpan_name}
Source0:        https://cpan.metacpan.org/authors/id/B/BB/BBB/%{cpan_name}-%{cpan_version}.tar.gz
Source1:        cpanspec.yml
Source100:      README.md
# PATCH-FIX-UPSTREAM https://github.com/rhandom/perl-net-server/issues/46
Patch0:         Net-Server-2.018-Fix-Net-Server-IP-sanity-check-for-AI_ADDRCONFIG.patch
# CVE-2026-124290: CPU exhaustion in read_until loop on EOF [bsc#]
Patch1:         perl-Net-Server-CVE-2026-124290.patch
# CVE-2026-124291: Indefinite server hold via TLS handshake without timeout [bsc#]
Patch2:         perl-Net-Server-CVE-2026-124291.patch
# CVE-2026-124292: Symlink vulnerability in root-opened log/pid files [bsc#]
Patch3:         perl-Net-Server-CVE-2026-124292.patch
# CVE-2026-124293: Detached thread count ignores max_servers [bsc#]
Patch4:         perl-Net-Server-CVE-2026-124293.patch
# CVE-2026-124294: Regex unanchored alternations in allow_deny rules [bsc#]
Patch5:         perl-Net-Server-CVE-2026-124294.patch
# CVE-2026-124295: Malformed request kills worker via re-thrown error [bsc#]
Patch6:         perl-Net-Server-CVE-2026-124295.patch
# CVE-2026-124296: Out-of-memory abort in exec_cgi via untrusted Content-Length [bsc#]
Patch7:         perl-Net-Server-CVE-2026-124296.patch
# CVE-2026-124297: Client certificate verification skipped [bsc#]
Patch8:         perl-Net-Server-CVE-2026-124297.patch
# CVE-2026-124298: Retains root's group privileges if group is not set [bsc#]
Patch9:         perl-Net-Server-CVE-2026-124298.patch
# CVE-2026-124299: chroot called without chdir allowing traversal [bsc#]
Patch10:         perl-Net-Server-CVE-2026-124299.patch
# CVE-2026-124300: Timeout alarm (SIGALRM) in handler terminates process [bsc#]
Patch11:         perl-Net-Server-CVE-2026-124300.patch
# CVE-2026-124301: Process exhaustion: child returning to accept loop [bsc#]
Patch12:         perl-Net-Server-CVE-2026-124301.patch
# CVE-2026-124302: Double free of TLS session when socket is closed twice [bsc#]
Patch13:         perl-Net-Server-CVE-2026-124302.patch
# CVE-2026-124303: Stale OpenSSL errors cause fatal die on unclean disconnect [bsc#]
Patch14:         perl-Net-Server-CVE-2026-124303.patch
# CVE-2026-124304: getline returns empty string instead of undef on EOF [bsc#]
Patch15:         perl-Net-Server-CVE-2026-124304.patch
# CVE-2026-124305: World-readable lock_file allows local DoS via flock [bsc#]
Patch16:         perl-Net-Server-CVE-2026-124305.patch
# CVE-2026-124306: Path traversal bypasses reverse-proxy ACLs [bsc#]
Patch17:         perl-Net-Server-CVE-2026-124306.patch
# CVE-2026-135843: Blocked write during response ignores timeout alarm [bsc#]
Patch18:         perl-Net-Server-CVE-2026-135843.patch
BuildArch:      noarch
BuildRequires:  perl
BuildRequires:  perl-macros
Provides:       perl(Net::Server) = %{version}
Provides:       perl(Net::Server::Daemonize) = 0.60.0
Provides:       perl(Net::Server::Fork)
Provides:       perl(Net::Server::HTTP)
Provides:       perl(Net::Server::INET)
Provides:       perl(Net::Server::INET::Handle)
Provides:       perl(Net::Server::IP)
Provides:       perl(Net::Server::Log::Log::Log4perl)
Provides:       perl(Net::Server::Log::Sys::Syslog)
Provides:       perl(Net::Server::MultiType)
Provides:       perl(Net::Server::Multiplex)
Provides:       perl(Net::Server::Multiplex::MUX)
Provides:       perl(Net::Server::PSGI)
Provides:       perl(Net::Server::PreFork)
Provides:       perl(Net::Server::PreForkSimple)
Provides:       perl(Net::Server::Proto)
Provides:       perl(Net::Server::Proto::SSL)
Provides:       perl(Net::Server::Proto::SSLEAY)
Provides:       perl(Net::Server::Proto::TCP)
Provides:       perl(Net::Server::Proto::UDP)
Provides:       perl(Net::Server::Proto::UNIX)
Provides:       perl(Net::Server::Proto::UNIXDGRAM)
Provides:       perl(Net::Server::SIG) = 0.30.0
Provides:       perl(Net::Server::Single)
Provides:       perl(Net::Server::Thread)
Provides:       perl(Net::Server::TiedHandle)
%undefine       __perllib_provides
%{perl_requires}

%description
'Net::Server' is an extensible, generic Perl server engine.

'Net::Server' attempts to be a generic server as in 'Net::Daemon' and
'NetServer::Generic'. It includes with it the ability to run as an inetd
process ('Net::Server::INET'), a single connection server ('Net::Server' or
'Net::Server::Single'), a forking server ('Net::Server::Fork'), a
preforking server which maintains a constant number of preforked children
('Net::Server::PreForkSimple'), or as a managed preforking server which
maintains the number of children based on server load
('Net::Server::PreFork'). In all but the inetd type, the server provides
the ability to connect to one or to multiple server ports.

The additional server types are made possible via "personalities" or sub
classes of the 'Net::Server'. By moving the multiple types of servers out
of the main 'Net::Server' class, the 'Net::Server' concept is easily
extended to other types (in the near future, we would like to add a
"Thread" personality).

'Net::Server' borrows several concepts from the Apache Webserver.
'Net::Server' uses "hooks" to allow custom servers such as SMTP, HTTP,
POP3, etc. to be layered over the base 'Net::Server' class. In addition the
'Net::Server::PreFork' class borrows concepts of min_start_servers,
max_servers, and min_waiting servers. 'Net::Server::PreFork' also uses the
concept of an flock serialized accept when accepting on multiple ports
(PreFork can choose between flock, IPC::Semaphore, and pipe to control
serialization).

%prep
%autosetup -n %{cpan_name}-%{cpan_version} -p1

find . -type f ! -path "*/t/*" ! -name "*.pl" ! -path "*/bin/*" ! -path "*/script/*" ! -path "*/scripts/*" ! -name "configure" -print0 | xargs -0 chmod 644

%build
perl Makefile.PL INSTALLDIRS=vendor
%make_build

%check
make test

%install
%perl_make_install
%perl_process_packlist
%perl_gen_filelist

%files -f %{name}.files
%doc Changes examples README
%license LICENSE

%changelog
