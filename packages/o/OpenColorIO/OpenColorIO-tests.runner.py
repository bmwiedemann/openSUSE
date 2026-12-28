#!/usr/bin/python3
# SPDX-License-Identifier: BSD-3-Clause
# Driver for the installed OpenColorIO Python test suite.

import os
import sys
import unittest

selfdir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(selfdir, "python"))

# OpenColorIOTestSuite treats extra argv as a build directory. There is no
# build tree here, so keep it from taking that branch and let it derive the
# installed test data path from its own location.
sys.argv = [sys.argv[0]]

import OpenColorIOTestSuite


def main():
    suite = OpenColorIOTestSuite.suite()
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=2)
    result = runner.run(suite)

    failures = len(result.failures) + len(result.errors)
    skipped = len(result.skipped)
    passed = result.testsRun - failures - skipped

    for test, reason in result.skipped:
        print("skip %s (%s)" % (test, reason))

    for test, tb in result.failures + result.errors:
        print("FAIL %s" % test)
        for line in tb.rstrip().splitlines():
            print("    " + line)

    print("SUMMARY: pass=%d fail=%d skip=%d" % (passed, failures, skipped))

    if failures > 0 or result.testsRun == 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
