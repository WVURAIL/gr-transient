cmake_minimum_required(VERSION 3.16)
project(transient-search VERSION 1.0 LANGUAGES CXX)

if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE Release)
endif()

find_package(Gnuradio "3.10" REQUIRED COMPONENTS runtime)
include(GrPython)
include(GrPybind)

# The build folder holds a complete copy of the package, which the test uses.
set(BUILD_PACKAGE ${CMAKE_BINARY_DIR}/python/gnuradio/transient_search)
configure_file(python/gnuradio/transient_search/__init__.py ${BUILD_PACKAGE}/__init__.py COPYONLY)

pybind11_add_module(transient_search_python lib/dedispersion_impl.cc lib/python_bindings.cc)
target_link_libraries(transient_search_python PRIVATE gnuradio::gnuradio-runtime)
set_target_properties(transient_search_python PROPERTIES LIBRARY_OUTPUT_DIRECTORY ${BUILD_PACKAGE})

install(TARGETS transient_search_python LIBRARY DESTINATION ${GR_PYTHON_DIR}/gnuradio/transient_search)
install(FILES python/gnuradio/transient_search/__init__.py DESTINATION ${GR_PYTHON_DIR}/gnuradio/transient_search)
install(FILES grc/radio_astro_dedispersion.block.yml DESTINATION share/gnuradio/grc/blocks)

enable_testing()
add_test(NAME dedispersion COMMAND ${PYTHON_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/tests/test_dedispersion.py)
set_tests_properties(dedispersion PROPERTIES
    ENVIRONMENT "PYTHONPATH=${CMAKE_BINARY_DIR}/python;PYTHONNOUSERSITE=1")
