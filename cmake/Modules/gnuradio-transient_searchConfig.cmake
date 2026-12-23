find_package(PkgConfig)

PKG_CHECK_MODULES(PC_GR_TRANSIENT_SEARCH gnuradio-transient_search)

FIND_PATH(
    GR_TRANSIENT_SEARCH_INCLUDE_DIRS
    NAMES gnuradio/transient_search/api.h
    HINTS $ENV{TRANSIENT_SEARCH_DIR}/include
        ${PC_TRANSIENT_SEARCH_INCLUDEDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/include
          /usr/local/include
          /usr/include
)

FIND_LIBRARY(
    GR_TRANSIENT_SEARCH_LIBRARIES
    NAMES gnuradio-transient_search
    HINTS $ENV{TRANSIENT_SEARCH_DIR}/lib
        ${PC_TRANSIENT_SEARCH_LIBDIR}
    PATHS ${CMAKE_INSTALL_PREFIX}/lib
          ${CMAKE_INSTALL_PREFIX}/lib64
          /usr/local/lib
          /usr/local/lib64
          /usr/lib
          /usr/lib64
          )

include("${CMAKE_CURRENT_LIST_DIR}/gnuradio-transient_searchTarget.cmake")

INCLUDE(FindPackageHandleStandardArgs)
FIND_PACKAGE_HANDLE_STANDARD_ARGS(GR_TRANSIENT_SEARCH DEFAULT_MSG GR_TRANSIENT_SEARCH_LIBRARIES GR_TRANSIENT_SEARCH_INCLUDE_DIRS)
MARK_AS_ADVANCED(GR_TRANSIENT_SEARCH_LIBRARIES GR_TRANSIENT_SEARCH_INCLUDE_DIRS)
