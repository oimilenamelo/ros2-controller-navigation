# CMake generated Testfile for 
# Source directory: /home/milena/navigation/src/costmap_converter/costmap_converter
# Build directory: /home/milena/navigation/build/costmap_converter
# 
# This file includes the relevant testing commands required for 
# testing this directory and lists subdirectories to be tested as well.
add_test(test_costmap_polygons "/usr/bin/python3" "-u" "/opt/ros/jazzy/share/ament_cmake_test/cmake/run_test.py" "/home/milena/navigation/build/costmap_converter/test_results/costmap_converter/test_costmap_polygons.gtest.xml" "--package-name" "costmap_converter" "--output-file" "/home/milena/navigation/build/costmap_converter/ament_cmake_gtest/test_costmap_polygons.txt" "--command" "/home/milena/navigation/build/costmap_converter/test_costmap_polygons" "--gtest_output=xml:/home/milena/navigation/build/costmap_converter/test_results/costmap_converter/test_costmap_polygons.gtest.xml")
set_tests_properties(test_costmap_polygons PROPERTIES  LABELS "gtest" REQUIRED_FILES "/home/milena/navigation/build/costmap_converter/test_costmap_polygons" TIMEOUT "60" WORKING_DIRECTORY "/home/milena/navigation/build/costmap_converter" _BACKTRACE_TRIPLES "/opt/ros/jazzy/share/ament_cmake_test/cmake/ament_add_test.cmake;125;add_test;/opt/ros/jazzy/share/ament_cmake_gtest/cmake/ament_add_gtest_test.cmake;95;ament_add_test;/opt/ros/jazzy/share/ament_cmake_gtest/cmake/ament_add_gtest.cmake;93;ament_add_gtest_test;/home/milena/navigation/src/costmap_converter/costmap_converter/CMakeLists.txt;90;ament_add_gtest;/home/milena/navigation/src/costmap_converter/costmap_converter/CMakeLists.txt;0;")
subdirs("gtest")
