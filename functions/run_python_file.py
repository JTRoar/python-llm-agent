import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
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
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        elif not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        elif not target_path.endswith('.py'): #if filename does not end with '.py'
            return f'Error: "{file_path}" is not a Python file'
        else: #get to werk. 
            command = ["python", target_path]
            output_string = []
            if args != None:
                command.extend(args)
                subprocess_complete = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, encoding="utf-8")
                
            else:
                subprocess_complete = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30, encoding="utf-8")
            
            #build output strings based on what subprocess did
            #if returncode is anything other than 0
            if subprocess_complete.returncode != 0:
                output_string.append(f'Process exited with code {subprocess_complete.returncode}')
                return output_string
            #if stderr AND stdout both are empty
            #both will return "" if empty because we are setting encoding, which turns
            #it into a string output automatically. So can't check for None since it
            #will be a string
            elif subprocess_complete.stderr == "" and subprocess_complete.stdout == "":
                output_string.append('No output produced')
                return output_string
            else:
                output_string.append(f'STDOUT: {subprocess_complete.stdout} \n STDERR: {subprocess_complete.stderr}')
                return "\n".join(output_string)
                
            


    except subprocess.TimeoutExpired:
        return "The command timed out after 30 seconds."
    except Exception as e:
        return f'Error: executing Python file: {e}'

#make sure to import: from google.genai import types
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run the python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(#string must match the variable above
                type=types.Type.STRING,
                description="Directory path we are working in relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(#string must match the variable above
                type=types.Type.STRING,
                description="The command to run"
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="optional list of arguments to pass to the python script"
            )
        },
        required=["working_directory", "file_path"]
    ),
)