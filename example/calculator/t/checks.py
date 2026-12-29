#!/usr/bin/env python3
"""The calculator's checks: the shared ones (workbench/tools/checks.py,
whose first lines say what each does), and none of its own yet."""

import os
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'workbench', 'tools'))
import checks

checks.main(sys.argv[1:], root=ROOT, ext='.lang', impl=('bin/', 'compiler/', 'runtime/', 'lib/'))
