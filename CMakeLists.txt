cmake_minimum_required(VERSION 4.1)
project(SmallPlatformer CXX C)
set(CMAKE_CXX_STANDARD 26)

find_package(glfw3 REQUIRED)
find_package(OpenGL REQUIRED)

add_executable(SmallPlatformer main.cpp
        extern/glad/src/glad.c
        extern/glad/include/glad.h)
target_include_directories(SmallPlatformer PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/extern/glad/include)
target_link_libraries(SmallPlatformer PRIVATE glfw OpenGL::GL)