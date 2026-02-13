# make a tiny scratch script at the root, e.g. debug_paths.py
import os

working_directory = "calculator"
file_path = "pkg/calculator.py"

absolute_path = os.path.abspath(working_directory)
target_path = os.path.normpath(os.path.join(absolute_path, file_path))

print("absolute_path:", absolute_path)
print("target_path:", target_path)
print("isfile(target_path):", os.path.isfile(target_path))
