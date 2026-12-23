# Copyright 2020 Free Software Foundation, Inc.
#
# This file is part of GNU Radio
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

########################################################################
# Check if there is C++ code at all
########################################################################
if(NOT transient_search_sources)
    MESSAGE(STATUS "No C++ sources... skipping python bindings")
    return()
endif(NOT transient_search_sources)

########################################################################
# Check for pygccxml
########################################################################
GR_PYTHON_CHECK_MODULE_RAW(
    "pygccxml"
    "import pygccxml"
    PYGCCXML_FOUND
    )

# GNU Radio's own pybind11, not one from an active Python environment such as conda
find_package(pybind11 REQUIRED NO_SYSTEM_ENVIRONMENT_PATH)
include(GrPybind)

########################################################################
# Python Bindings
########################################################################

list(APPEND transient_search_python_files
    dedispersion_python.cc
    python_bindings.cc)

GR_PYBIND_MAKE_OOT(transient_search
   ../../..
   gr::transient_search
   "${transient_search_python_files}")

# copy in bindings .so file for use in QA test module
add_custom_target(
  copy_bindings_for_tests ALL
  COMMAND
    ${CMAKE_COMMAND} -E copy "${CMAKE_CURRENT_BINARY_DIR}/*.so"
    ${CMAKE_BINARY_DIR}/test_modules/gnuradio/transient_search/
  DEPENDS transient_search_python)

install(TARGETS transient_search_python DESTINATION ${GR_PYTHON_DIR}/gnuradio/transient_search COMPONENT pythonapi)
