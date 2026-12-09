# CipherGBA Linux desktop and independent emulator core.
cmake_minimum_required(VERSION 3.16)
project(CipherGBA VERSION 0.4.0 LANGUAGES C CXX)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
option(PIXELGBA_ENABLE_LTO "Enable link-time optimization in Release builds" ON)
if(PIXELGBA_ENABLE_LTO)
    include(CheckIPOSupported)
    check_ipo_supported(RESULT PIXELGBA_HAS_IPO OUTPUT PIXELGBA_IPO_REASON)
    if(PIXELGBA_HAS_IPO)
        set(CMAKE_INTERPROCEDURAL_OPTIMIZATION_RELEASE TRUE)
        set(CMAKE_INTERPROCEDURAL_OPTIMIZATION_RELWITHDEBINFO TRUE)
    else()
        message(STATUS "LTO unavailable: ${PIXELGBA_IPO_REASON}")
    endif()
endif()
find_package(ZLIB REQUIRED)
option(PIXELGBA_BUILD_GUI "Build the desktop frontend" ON)
if(NOT CMAKE_SYSTEM_NAME STREQUAL "Linux")
    message(FATAL_ERROR "CipherGBA desktop supports Linux only")
endif()
set(CIPHERGBA_SELECTED_FRONTEND X11)
if(NOT PIXELGBA_BUILD_GUI)
    set(CIPHERGBA_SELECTED_FRONTEND NONE)
endif()
message(STATUS "CipherGBA frontend: ${CIPHERGBA_SELECTED_FRONTEND}")
add_subdirectory(CipherGBA_Core)
add_subdirectory(CipherGBA_Frontend)

# Optional synthetic battery/save-state regression, disabled for release builds.
option(CIPHERGBA_BUILD_PERSISTENCE_SMOKE "Build CI battery/state regression" OFF)
if(CIPHERGBA_BUILD_PERSISTENCE_SMOKE)
    add_executable(CipherGBA_PersistenceSmoke .github/scripts/core_persistence_smoke.cpp)
    target_include_directories(CipherGBA_PersistenceSmoke PRIVATE
        "${PROJECT_SOURCE_DIR}/CipherGBA_Core/include"
        "${PROJECT_SOURCE_DIR}/CipherGBA_Frontend/src")
    target_link_libraries(CipherGBA_PersistenceSmoke PRIVATE
        CipherGBA_Core_Static ZLIB::ZLIB ${CMAKE_DL_LIBS})
    set_target_properties(CipherGBA_PersistenceSmoke PROPERTIES
        RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/persistence-tools")
    # ROM-free ARM7TDMI Thumb peripheral timing regression.
    add_executable(CipherGBA_CpuPhaseSmoke .github/scripts/cpu_io_phase_smoke.cpp)
    target_include_directories(CipherGBA_CpuPhaseSmoke PRIVATE
        "${PROJECT_SOURCE_DIR}/CipherGBA_Core/include")
    target_link_libraries(CipherGBA_CpuPhaseSmoke PRIVATE
        CipherGBA_Core_Static ZLIB::ZLIB ${CMAKE_DL_LIBS})
    set_target_properties(CipherGBA_CpuPhaseSmoke PROPERTIES
        RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/persistence-tools")
endif()
