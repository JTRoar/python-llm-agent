import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        #get the absolute path of the working_directory parameter passed to this function
        absolute_path = os.path.abspath(working_directory)

        #now make the full path to the target directory with os.path.join
        #os.path.normpath will take any ".." type things and turn them into the tru path, not the shorthand
        target_path = os.path.normpath(os.path.join(absolute_path, file_path))

        #check to see if the `target_path` falls within the absolute working directory path `absolute_path`
        #Will be True or False
        valid_target_dir = os.path.commonpath([absolute_path, target_path]) == absolute_path

        #start main function work here
        if not valid_target_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        else: #read file and return its contents as a string
            
            with open(target_path, "r") as f: #open the file at target path in "r" read mode, f in this case probably short for 'file'
                file_content_string = f.read(MAX_CHARS)
                #see if there's anymore in the file. If there is (essentially seeing if we can get one more past MAX_CHARS)
                if f.read(1): #if it can read one more char, return True and print below
                    file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                #return the content you want so desperately
                return file_content_string
    
    #start all exceptions here, main work done
    except Exception as e:
        return f'Error: {e}'

#make sure to import: from google.genai import types
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists contents of a specified file relative to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(#string must match the variable above
                type=types.Type.STRING,
                description="Directory path point to the file to get the content of, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(#string must match the variable above
                type=types.Type.STRING,
                description="The path provided by the user, this points to the target file to read contents of"
            )
        },
        required=["working_directory", "file_path"]
    ),
)