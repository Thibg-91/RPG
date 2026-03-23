project(rpg_exe)

add_executable(${PROJECT_NAME}
   src/main.cpp
)

target_link_libraries(${PROJECT_NAME} PRIVATE
   sfml-graphics
   sfml-window
   sfml-system
)

# target_link_libraries(${PROJECT_NAME} PRIVATE
#    rpg_lib
# )