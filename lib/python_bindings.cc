/*
 * Copyright 2021 Free Software Foundation, Inc.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

// Makes the dedispersion block available in Python.

#include "dedispersion.h"

#include <pybind11/pybind11.h>

namespace py = pybind11;

PYBIND11_MODULE(transient_search_python, m)
{
    // GNU Radio's own module defines the base classes.
    py::module::import("gnuradio.gr");

    using gr::transient_search::dedispersion;
    py::class_<dedispersion, gr::block, gr::basic_block, std::shared_ptr<dedispersion>>(m, "dedispersion")
        .def(py::init(&dedispersion::make),
             py::arg("vec_length"), py::arg("dms"), py::arg("f_obs"),
             py::arg("bw"), py::arg("t_int"), py::arg("nt"));
}
