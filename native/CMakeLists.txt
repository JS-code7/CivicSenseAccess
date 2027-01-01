cmake_minimum_required(VERSION 3.21)

option(BUILD_QT_APP "Build Qt 6 QML application" ON)
option(BUILD_TESTS "Build C++ unit tests" ON)
set(CIVICSENSE_DEFAULT_API_URL "" CACHE STRING "Default HTTPS FastAPI backend URL compiled into the native app")

add_library(civicsense_core STATIC
    src/domain/engines.cpp
    src/theme/ThemeManager.cpp
)
target_include_directories(civicsense_core PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}/include
)
target_compile_features(civicsense_core PUBLIC cxx_std_20)

if(BUILD_TESTS)
    add_executable(civicsense_core_tests tests/test_core.cpp)
    target_link_libraries(civicsense_core_tests PRIVATE civicsense_core)
    add_test(NAME civicsense_core_tests COMMAND civicsense_core_tests)

    add_executable(civicsense_theme_tests tests/test_theme.cpp)
    target_link_libraries(civicsense_theme_tests PRIVATE civicsense_core)
    add_test(NAME civicsense_theme_tests COMMAND civicsense_theme_tests)
endif()

if(BUILD_QT_APP)
    find_package(Qt6 6.5 QUIET COMPONENTS Core Gui Qml Quick QuickControls2 QuickEffects Sql Network)
    if(Qt6_FOUND)
        qt_standard_project_setup(REQUIRES 6.5)
        if(QT_KNOWN_POLICY_QTP0004)
            qt_policy(SET QTP0004 NEW)
        endif()
        qt_add_executable(civicsense_app
            app/main.cpp
        )
        if(NOT CIVICSENSE_DEFAULT_API_URL STREQUAL "")
            target_compile_definitions(civicsense_app PRIVATE
                CIVICSENSE_DEFAULT_API_URL="${CIVICSENSE_DEFAULT_API_URL}"
            )
        endif()
        set_source_files_properties(
            qml/assets/civic-community-illustration.png
            PROPERTIES QT_RESOURCE_ALIAS "assets/civic-community-illustration.png"
        )
        qt_add_qml_module(civicsense_app
            URI CivicSense
            VERSION 2.0
            QML_FILES
                qml/Main.qml
                qml/themes/CivicTheme.qml
                qml/themes/ThemeRoot.qml
                qml/themes/KidsTheme.qml
                qml/themes/EverydayTheme.qml
                qml/themes/WonderlandTheme.qml
                qml/themes/HighContrastTheme.qml
                qml/components/GlassSurface.qml
                qml/components/StatusChip.qml
                qml/components/SourceEvidenceCard.qml
                qml/components/ConfirmActionDialog.qml
                qml/components/PageBurnOverlay.qml
                qml/components/CivicButton.qml
                qml/components/CivicTextField.qml
                qml/components/CivicHeader.qml
                qml/components/CivicSectionHeader.qml
                qml/components/CivicEmptyState.qml
                qml/components/CivicBottomNavigation.qml
                qml/components/CivicLoadingState.qml
                qml/components/CivicProgressIndicator.qml
                qml/screens/SplashScreen.qml
                qml/screens/OnboardingScreen.qml
                qml/screens/SignInScreen.qml
                qml/screens/HomeScreen.qml
                qml/screens/AskScreen.qml
                qml/screens/HealthScreen.qml
                qml/screens/GovernmentScreen.qml
                qml/screens/EverydayScreen.qml
                qml/screens/MySpaceScreen.qml
                qml/screens/ChooseExperienceScreen.qml
                qml/screens/AacScreen.qml
                qml/screens/EmergencyScreen.qml
                qml/screens/EegResearchScreen.qml
            RESOURCES
                qml/assets/civic-community-illustration.png
        )
        target_link_libraries(civicsense_app PRIVATE
            civicsense_core
            Qt6::Core
            Qt6::Gui
            Qt6::Qml
            Qt6::Quick
            Qt6::QuickControls2
            Qt6::QuickEffects
            Qt6::Sql
            Qt6::Network
        )
        set_target_properties(civicsense_app PROPERTIES
            MACOSX_BUNDLE TRUE
            WIN32_EXECUTABLE TRUE
        )
    else()
        message(STATUS "Qt6 not found: building civicsense_core and unit tests only. Pass -DCMAKE_PREFIX_PATH=<qt6_path> to build civicsense_app.")
    endif()
endif()
