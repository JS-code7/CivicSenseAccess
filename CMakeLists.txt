cmake_minimum_required(VERSION 3.21)
project(CivicSenseAccess VERSION 2.0.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

option(BUILD_QT_APP "Build the Qt 6 / QML native application when Qt6 is available" ON)
option(BUILD_TESTS "Build C++ unit tests" ON)

if(BUILD_TESTS)
    enable_testing()
endif()

add_subdirectory(native)
