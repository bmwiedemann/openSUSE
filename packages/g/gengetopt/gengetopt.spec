#
# spec file for package gengetopt
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2026 Andreas Stieger <Andreas.Stieger@gmx.de>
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


Name:           gengetopt
Version:        2.23.1
Release:        0
Summary:        Commandline parser generator
License:        GPL-3.0-or-later
URL:            https://www.gnu.org/software/gengetopt/
Source0:        https://ftp.gnu.org/gnu/gengetopt/%{name}-%{version}.tar.xz
Source1:        https://ftp.gnu.org/gnu/gengetopt/%{name}-%{version}.tar.xz.sig
Source2:        %{name}.keyring
Source3:        gengetopt-tests-run
Patch0:         gengetopt-2.23.1-gcc.patch
BuildRequires:  c++_compiler
BuildRequires:  makeinfo

%description
Gengetopt is a tool to generate C code to parse getopt styled command line
arguments.
It's similar or even more powerful than the well known libpopt but does not
add any run or compile time dependencies to your projects. Moreover
reading/writing the options from/to config files is also supported.

%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       diffutils
Requires:       grep
Requires:       sed

%description tests
The upstream GNU gengetopt testsuite, built from the same source as the
installed gengetopt. It exercises the generated command line parsers and
the gengetopt tool itself.
Run %{_libexecdir}/%{name}-tests/run to execute the tests.

%prep
%autosetup -p1

%build
%configure
%make_build
%make_build check TESTS=

%install
%make_install

# our system's getopt.h has getopt_long() on board, no need to install sources
rm -rf %{buildroot}%{_datadir}/%{name}
# info's dir file is not auto ignored on some systems
rm -rf %{buildroot}%{_infodir}/dir
# documentation is handled by doc macr
rm -rf %{buildroot}%{_datadir}/doc/%{name}

# upstream testsuite; the test programs are check_PROGRAMS, built at the
# end of the build section so the install section can ship them
testprogs="canonize-names default_cmdline default_values more_than_once no_multi_strings no_multi_types no_optgiven no_optgiven2 no_prog_name no_strings no_unnamed test_all_opts test_all_opts_option_help test_conf_parser test_conf_parser_file_save test_conf_parser_ov test_conf_parser_ov2 test_conf_parser_ov3 test_conf_parser_ov4 test_groups test_groups_flags test_groups_option_help test_manual_help test_manual_help_args test_modes test_modes_option_help test_multiple test_multiple_parsers test_newlines test_no_options test_only_flags test_sections test_sections_option_help test_simple_multiple test_text test_usage test_unamed test_unnamed test_values"
testscripts="more_than_once.sh no_optgiven.sh test_all_opts.sh test_all_opts_file_save.sh test_conf_parser.sh test_conf_parser_err.sh test_conf_parser_err_string.sh test_conf_parser_grp.sh test_conf_parser_ov.sh test_conf_parser_ov2.sh test_conf_parser_ov3.sh test_conf_parser_ov4.sh test_default_values.sh test_dep.sh test_groups.sh test_groups_flags.sh test_manual_help.sh test_manual_help_args.sh test_modes.sh test_multiple.sh test_multiple_err.sh test_multiple_parsers.sh test_output_dir.sh test_output_dirs.sh test_sections.sh test_show_help.sh test_simple_multiple.sh test_simple_multiple_default.sh test_unamed.sh test_unnamed.sh test_values.sh test_values_err.sh test_wrong_ggo.sh"
testdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d "$testdir/wrong_ggo"
install -m 0755 %{SOURCE3} "$testdir/run"
for t in $testprogs; do
    if [ -x "tests/.libs/$t" ]; then
        install -m 0755 "tests/.libs/$t" "$testdir/$t"
    else
        install -m 0755 "tests/$t" "$testdir/$t"
    fi
done
for s in $testscripts; do
    install -m 0755 "tests/$s" "$testdir/$s"
done
install -m 0644 tests/test_conf.conf tests/test_conf2.conf tests/test_conf3.conf \
    tests/test_conf_err.conf tests/test_conf_err_string.conf \
    tests/test_conf_err_string2.conf tests/test_conf_inc.conf \
    tests/test_conf_inc2.conf tests/test_conf_inc_inc.conf \
    tests/test_all_opts_cmd.ggo tests/test_values_cmd.ggo tests/cmdline.ggo \
    "$testdir/"
install -m 0644 tests/wrong_ggo/*.ggo tests/wrong_ggo/*.err "$testdir/wrong_ggo/"
for f in test_output_dir.sh test_output_dirs.sh test_show_help.sh test_wrong_ggo.sh; do
    grep -q '$(cd ../src; pwd)/gengetopt' "$testdir/$f" || { echo "gengetopt path not found in $f" >&2; exit 1; }
    sed -i 's|$(cd ../src; pwd)/gengetopt|%{_bindir}/gengetopt|g' "$testdir/$f"
done
# every test the upstream Makefile lists must be in the package
for t in $(make -C tests -s --no-print-directory --eval='print-tests: ; @echo $(TESTS)' print-tests); do
    [ -f "$testdir/$t" ] || { echo "test $t from tests/Makefile is not installed" >&2; exit 1; }
done

%check
%make_build check

%files
%license COPYING LICENSE
%doc ChangeLog NEWS README THANKS
%doc doc/*.h doc/*.c doc/*.ggo doc/README.example
%{_bindir}/%{name}
%{_infodir}/%{name}.info%{?ext_info}
%{_infodir}/index.info%{?ext_info}
%{_mandir}/man1/%{name}.1%{?ext_man}

%files tests
%dir %{_libexecdir}/%{name}-tests
%{_libexecdir}/%{name}-tests/*
%{_libexecdir}/%{name}-tests/wrong_ggo/*

%changelog
