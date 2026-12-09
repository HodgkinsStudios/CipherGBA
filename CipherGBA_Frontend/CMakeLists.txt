# Linux X11 frontend; embed the canonical icon for the window and About panel.
find_package(Python3 COMPONENTS Interpreter REQUIRED)
set(CIPHERGBA_GENERATED_ARTWORK "${CMAKE_CURRENT_BINARY_DIR}/BrandArtwork.hpp")
execute_process(
    COMMAND "${Python3_EXECUTABLE}"
        "${PROJECT_SOURCE_DIR}/packaging/branding/generate_embedded_artwork.py"
        "${PROJECT_SOURCE_DIR}/assets/branding/ciphergba_icon.png"
        "${CIPHERGBA_GENERATED_ARTWORK}"
    RESULT_VARIABLE CIPHERGBA_EMBED_STATUS)
if(NOT CIPHERGBA_EMBED_STATUS EQUAL 0)
    message(FATAL_ERROR "Failed to generate embedded CipherGBA artwork")
endif()
if(CIPHERGBA_SELECTED_FRONTEND STREQUAL "X11")
    add_library(ciphergba_frontend_support STATIC src/Paths.cpp src/Bindings.cpp src/CheatCodes.cpp)
    target_include_directories(ciphergba_frontend_support PUBLIC "${CMAKE_CURRENT_SOURCE_DIR}/include")
    target_link_libraries(ciphergba_frontend_support PUBLIC CipherGBA_Core)
    target_compile_options(ciphergba_frontend_support PRIVATE -Wall -Wextra -Wpedantic)
    find_package(X11 REQUIRED)
    add_executable(CipherGBA src/AppX11.cpp)
    target_include_directories(CipherGBA PRIVATE ${X11_INCLUDE_DIR})
    target_link_libraries(CipherGBA PRIVATE ciphergba_frontend_support ${X11_LIBRARIES} ${CMAKE_DL_LIBS} ZLIB::ZLIB)
    target_compile_options(CipherGBA PRIVATE -Wall -Wextra -Wpedantic -O2)

endif()
if(TARGET CipherGBA)
    target_include_directories(CipherGBA PRIVATE "${CMAKE_CURRENT_BINARY_DIR}" "${PROJECT_SOURCE_DIR}/packaging/branding")
    target_compile_features(CipherGBA PRIVATE cxx_std_17)
    target_compile_definitions(CipherGBA PRIVATE CIPHERGBA_VERSION="${PROJECT_VERSION}")
    set_target_properties(CipherGBA PROPERTIES
        RUNTIME_OUTPUT_DIRECTORY "${PROJECT_SOURCE_DIR}/bin"
        BUILD_RPATH "$ORIGIN" INSTALL_RPATH "$ORIGIN")
    install(TARGETS CipherGBA RUNTIME DESTINATION bin)
    if(CMAKE_SYSTEM_NAME STREQUAL "Linux")
        install(FILES "${PROJECT_SOURCE_DIR}/packaging/linux/io.github.hodgkinsstudios.CipherGBA.desktop"
            DESTINATION share/applications)
        option(CIPHERGBA_RESIZE_INSTALL_ICON
            "Generate a real 256x256 application icon during package builds" OFF)
        set(CIPHERGBA_ICON_FILE "${PROJECT_SOURCE_DIR}/assets/branding/ciphergba_icon.png")
        if(CIPHERGBA_RESIZE_INSTALL_ICON)
            find_package(Python3 COMPONENTS Interpreter REQUIRED)
            set(CIPHERGBA_ICON_FILE "${CMAKE_CURRENT_BINARY_DIR}/ciphergba_install_256.png")
            execute_process(
                COMMAND "${Python3_EXECUTABLE}"
                    "${PROJECT_SOURCE_DIR}/packaging/linux/resize_png.py"
                    "${PROJECT_SOURCE_DIR}/assets/branding/ciphergba_icon.png"
                    "${CIPHERGBA_ICON_FILE}"
                RESULT_VARIABLE CIPHERGBA_ICON_RESULT)
            if(NOT CIPHERGBA_ICON_RESULT EQUAL 0)
                message(FATAL_ERROR "Could not prepare the 256x256 Linux desktop icon")
            endif()
        endif()
        install(FILES "${CIPHERGBA_ICON_FILE}"
            DESTINATION share/icons/hicolor/256x256/apps
            RENAME io.github.hodgkinsstudios.CipherGBA.png)
    endif()
endif()
