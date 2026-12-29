#!/usr/bin/env python3
"""This language's checks: the shared ones (workbench/tools/checks.py,
whose first lines say what each does), and its own, written here: a
function that gives a list of failures, named in `own` below."""

import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'workbench', 'tools'))
import checks

checks.main(sys.argv[1:], root=ROOT,
            ext='.lang',                                        # what a program's name ends with
            impl=('bin/', 'compiler/', 'runtime/', 'lib/'),     # where the implementation is
            own={})
