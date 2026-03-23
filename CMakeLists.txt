cmake_minimum_required(VERSION 3.20)
project(myRPG)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(SFML REQUIRED COMPONENTS graphics window system)

# add_subdirectory(lib)
add_subdirectory(exe)