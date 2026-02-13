import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        #get the absolute path of the working_directory parameter passed to this function
        absolute_path = os.path.abspath(working_directory)

        #now make the full path to the target directory with os.path.join
        #os.path.normpath will take any ".." type things and turn them into the tru path, not the shorthand
        target_path = os.path.normpath(os.path.join(absolute_path, file_path))

        #check to see if the `target_path` falls within the absolute working directory path `absolute_path`
        #Will be True or False
        valid_target_dir = os.path.commonpath([absolute_path, target_path]) == absolute_path

        #check all parent_directories of `file_path` exist. If they do not, create them
        os.makedirs(os.path.dirname(target_path), exist_ok=True)
        
        #start main function work here
        if not valid_target_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        elif os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        else: #read file and return its contents as a string
            with open(target_path, "w") as f: #open file at target_path in write mode
                f.write(content) #overwrite the file at target_path with the `content` passed to this function
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Could not write to file: {e}'
    
#make sure to import: from google.genai import types
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write text to the specified python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(#string must match the variable above
                type=types.Type.STRING,
                description="Directory path we are working in relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(#string must match the variable above
                type=types.Type.STRING,
                description="the path pointing to the file to be written to"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to be written to the file"
            )
        },
        required=["working_directory", "file_path", "content"]
    ),
)