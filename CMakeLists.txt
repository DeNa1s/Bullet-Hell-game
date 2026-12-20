cmake_minimum_required(VERSION 3.15)
project(Orbit LANGUAGES CXX)

add_library(engine SHARED Cpp/engine.cpp)
target_compile_features(engine PRIVATE cxx_std_17)
if(MSVC)
    target_compile_options(engine PRIVATE /utf-8)
    set_property(TARGET engine PROPERTY MSVC_RUNTIME_LIBRARY "MultiThreaded")
endif()
# Python ???? DLL ????? ? engine.py
install(TARGETS engine RUNTIME DESTINATION Python)
