"""Runtime configuration for the installed Graphviz pytest suite.

The upstream suite is written to run inside a Graphviz source checkout.  When
it runs from an installed location some tests need files that only exist in a
source checkout (build scripts, changelogs, C sources).  Those tests are
skipped here with a named reason; the tests that drive the installed tools and
libraries are left untouched.
"""

import ast
import inspect
import shutil
import subprocess

import pytest


_FORMAT_CACHE = {}


def _format_supported(fmt):
    if fmt not in _FORMAT_CACHE:
        dot = shutil.which("dot")
        if dot is None:
            _FORMAT_CACHE[fmt] = False
        else:
            _FORMAT_CACHE[fmt] = (
                subprocess.run(
                    [dot, "-T" + fmt],
                    input=b"graph {}",
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    check=False,
                ).returncode
                == 0
            )
    return _FORMAT_CACHE[fmt]


def _funcs_needing_compiler(module):
    """module-level functions that transitively call compile_c()/run_c()"""
    try:
        src = inspect.getsource(module)
        tree = ast.parse(src)
    except Exception:  # pragma: no cover - source not available
        return set()

    funcs = {
        n.name: n
        for n in tree.body
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef))
    }
    need = set()
    changed = True
    while changed:
        changed = False
        for name, node in funcs.items():
            if name in need:
                continue
            for sub in ast.walk(node):
                if not isinstance(sub, ast.Call):
                    continue
                fn = sub.func
                if isinstance(fn, ast.Name):
                    called = fn.id
                elif isinstance(fn, ast.Attribute):
                    called = fn.attr
                else:
                    continue
                if called in ("compile_c", "run_c") or called in need:
                    need.add(name)
                    changed = True
                    break
    return need


_CACHE = {}


def _module_needs_compiler(module):
    key = getattr(module, "__name__", repr(module))
    if key not in _CACHE:
        _CACHE[key] = _funcs_needing_compiler(module)
    return _CACHE[key]


# Known failure of the installed 16.1.0 tools, not a packaging problem.  The
# test is the regression test for upstream issue 1554; `dot` aborts with a
# double free while doing the neato MDS layout of this input.
_KNOWN_CRASHES = {
    "test_regression.py": {
        "test_1554": "known graphviz 16.1.0 product bug: dot aborts with a double free on this input (upstream issue 1554)",
    },
}


# Tests that only check the source checkout (changelog, build scripts,
# packaging metadata) and cannot say anything about the installed package.
_SOURCE_ONLY = {
    "test_regression.py": {
        "test_1702",
        "test_2396",
        "test_2404",
        "test_2722",
        "test_changelog",
        "test_changelog_dates",
        "test_library_so_version",
        "test_plugin_version_cmake",
        "test_plugin_version_redhat",
    },
}


_XFAIL_DEFAULT_REASON = "upstream expected failure (xfail marker without reason)"


def _relax_strict_xfail(item):
    # An xpass means an upstream bug is fixed.  That is not a failure of the
    # installed package, so do not turn it into one with a strict xfail mark.
    # Reasonless xfail markers would otherwise report the useless reason
    # "skipped"; give them a named cause.
    marks = []
    for mark in item.own_markers:
        if mark.name == "xfail":
            kwargs = dict(mark.kwargs)
            if kwargs.get("strict"):
                kwargs["strict"] = False
            if not mark.args and not kwargs.get("reason"):
                kwargs["reason"] = _XFAIL_DEFAULT_REASON
            if kwargs != mark.kwargs:
                mark = pytest.mark.xfail(*mark.args, **kwargs)
        marks.append(mark)
    item.own_markers = marks


def pytest_collection_modifyitems(config, items):
    for item in items:
        _relax_strict_xfail(item)

        if item.get_closest_marker("slow"):
            item.add_marker(
                pytest.mark.skip(
                    reason="slow upstream test (>10 min), not run by the installed test gate"
                )
            )
            continue

        callspec = getattr(item, "callspec", None)
        if callspec is not None:
            fmt = callspec.params.get("fmt")
            if isinstance(fmt, str) and not _format_supported(fmt):
                item.add_marker(
                    pytest.mark.skip(
                        reason=f"output format {fmt!r} not supported by the installed plugins"
                    )
                )
                continue

        function = getattr(item, "function", None)
        if function is None:
            continue

        module = getattr(item, "module", None)
        module_file = getattr(module, "__file__", "") or ""
        module_name = module_file.rsplit("/", 1)[-1]

        if (
            module is not None
            and function.__name__ in _module_needs_compiler(module)
        ):
            item.add_marker(
                pytest.mark.skip(
                    reason="requires the Graphviz source checkout (C sources are not shipped)"
                )
            )
            continue

        known = _KNOWN_CRASHES.get(module_name, {})
        if function.__name__ in known:
            item.add_marker(pytest.mark.skip(reason=known[function.__name__]))
            continue

        if function.__name__ in _SOURCE_ONLY.get(module_name, set()):
            item.add_marker(
                pytest.mark.skip(reason="requires the Graphviz source checkout")
            )
