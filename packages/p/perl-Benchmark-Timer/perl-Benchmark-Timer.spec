#
# spec file for package perl-Benchmark-Timer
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


%define cpan_name Benchmark-Timer
Name:           perl-Benchmark-Timer
Version:        0.740.100
Release:        0
# 0.7401 -> normalize -> 0.740.100
%define cpan_version 0.7401
#Upstream: GPL-1.0-or-later
License:        GPL-2.0-or-later
Summary:        Benchmarking with statistical confidence
URL:            https://metacpan.org/release/%{cpan_name}
Source0:        https://cpan.metacpan.org/authors/id/D/DC/DCOPPIT/%{cpan_name}-%{cpan_version}.tar.gz
Source1:        cpanspec.yml
Source100:      README.md
BuildArch:      noarch
BuildRequires:  perl
BuildRequires:  perl-macros
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.64
Provides:       perl(Benchmark::Timer) = %{version}
Provides:       perl(Benchmark::Timer::Compare) = 0.740.0
%undefine       __perllib_provides
Recommends:     perl(Statistics::Distributions) >= 1.20
%{perl_requires}

%description
Benchmark::Timer times parts of a program. Wrap the code you want to time
in 'start()' and 'stop()' calls, with a tag naming it, and ask for a
report. Each start/stop pair is one trial, and a report gives the number of
trials, their total and their mean.

Because you place the calls yourself, you can time code where it runs, in
the middle of a real program and with its real data, rather than handing a
code reference to a benchmarking function. You can time several tags at
once, nest them, and alternate their trials, so that anything that changes
during the run, like the machine's load or CPU speed, affects them all
alike.

Give 'new()' a confidence and an error, and 'need_more_samples()' tells you
when you have run enough trials for the mean to be that accurate, using a t
distribution. Other options skip the first trials while caches warm up,
measure CPU time instead of wall time, drop outliers with a trimmed mean,
and divide by the number of runs when each trial runs the code several
times. The module warns if the trials are too short for the clock to time
well.

%prep
%autosetup -n %{cpan_name}-%{cpan_version} -p1

find . -type f ! -path "*/t/*" ! -name "*.pl" ! -path "*/bin/*" ! -path "*/script/*" ! -path "*/scripts/*" ! -name "configure" -print0 | xargs -0 chmod 644
# MANUAL BEGIN
sed -i -e 's/use inc::Module::Install;/use lib q[.];\nuse inc::Module::Install;/' Makefile.PL
sed -i -e 's,/usr/local/bin/perl,/usr/bin/perl,' delta.pl
# MANUAL END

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
%doc Changes README.md
%license LICENSE

%changelog
