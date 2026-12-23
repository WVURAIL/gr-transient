#
# Copyright 2008,2009 Free Software Foundation, Inc.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

# The presence of this file turns this directory into a Python package

'''
GNU Radio blocks for finding pulsars and fast radio bursts.
'''
import os

# import pybind11 generated symbols into the transient_search namespace
try:
    # this might fail if the module is python-only
    from .transient_search_python import *
except ModuleNotFoundError:
    pass

# import any pure python here
#
