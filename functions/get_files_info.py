import os
from google.genai import types 
def get_files_info(working_directory, directory="."):
    try:
        #get the absolute path of the working_directory parameter passed to this function
        absolute_path = os.path.abspath(working_directory)

        #now make the full path to the target directory with os.path.join
        #os.path.normpath will take any ".." type things and turn them into the tru path, not the shorthand
        full_path = os.path.normpath(os.path.join(absolute_path, directory))

        #check to see if the `full_path` falls within the absolute working directory path `absolute_path`
        #Will be True or False
        valid_target_dir = os.path.commonpath([absolute_path, full_path]) == absolute_path
    
        #verify you're passed is in the common target directory FIRST. 
        if not valid_target_dir: #so if valid_target_dir returns FALSE
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        #verify they are passing a directory that is common to the target directory 
        elif not os.path.isdir(full_path):
            return f'Error: "{directory}" is not a directory'
        else:
            dir_contents = os.listdir(full_path) #get the path we will iterate through
            return_string_list = []
            for item in dir_contents:
                item_full_path = os.path.normpath(os.path.join(full_path, item))
                return_string_list.append(f"- {item}: file_size={os.path.getsize(item_full_path)}, is_dir={os.path.isdir(item_full_path)}")
            #format the final string to return 
            final_string = "\n".join(return_string_list)
            if directory == ".":
                directory = "current directory"
                return f"Result for {directory}:\n{final_string}"
            else:
                return f"Result for '{directory}' directory:\n{final_string}"
  
    
    #start block for all our exception tests here
    except Exception as e:
        return f"Error: {e}"
    

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

