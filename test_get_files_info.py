import os
#to import from a subdirectory, following syntax applies:
#from DIRNAME.FILENAME import FUNCTION_NAME
from functions.get_files_info import get_files_info

#tests here
print(get_files_info("calculator", "."))

print(get_files_info("calculator", "pkg"))

print(get_files_info("calculator", "/bin"))

print(get_files_info("calculator", "../"))
