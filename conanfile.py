from conan import ConanFile
from conan.tools.cmake import CMake, cmake_layout
from conan.tools.files import copy
import os

class MyRPG(ConanFile):
   name = "myrpg"
   version = "0.1.0"
   settings = "os", "compiler", "build_type", "arch"
   generators = ["CMakeDeps", "CMakeToolchain"]
   default_options = {"sfml/*:shared": True, "sfml/*:graphics": True, "sfml/*:window": True, "sfml/*:audio": True}

   requires = (
      "sfml/2.6.1"
   )

   def build_requirements(self):
      self.tool_requires("cmake/3.27.9")

   def layout(self):
      cmake_layout(self)

   def build(self):
      cmake = CMake(self)
      cmake.configure()
      cmake.build()

   def package(self):
        copy(self, pattern="*.exe",
                   dst=os.path.join(self.package_folder, "bin"),
                   src=self.build_folder,
                   keep_path=False)

        copy(self, pattern="*.dll",
                   dst=os.path.join(self.package_folder, "bin"),
                   src=self.build_folder,
                   keep_path=False)
   
   def package_info(self):
      self.cpp_info.bindirs = ["bin"]