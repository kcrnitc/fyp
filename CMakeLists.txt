cmake_minimum_required(VERSION 3.5)
project(bcr_bot)

find_package(ament_cmake REQUIRED)

install(DIRECTORY launch meshes models urdf worlds rviz
    DESTINATION share/${PROJECT_NAME}/
)

install(DIRECTORY worlds/models/
    DESTINATION share/${PROJECT_NAME}/models/
)

install( DIRECTORY config/
         DESTINATION share/${PROJECT_NAME}/config)
         
         
install(PROGRAMS scripts/remapper.py scripts/joy_to_cmd_vel.py
        DESTINATION lib/${PROJECT_NAME})

ament_package()
