import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the Python file at the specified filepath, which must be within the given working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to run, relative to the working directory.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):
    
    path = os.path.join(working_directory, file_path)
    abs_path = os.path.abspath(os.path.join(working_directory, file_path))
    dir_abs_path = os.path.abspath(working_directory)

    if not dir_abs_path in abs_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.exists(path):
        return f'Error: File "{file_path}" not found.'
    elif file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file.'

    args_string = f'uv run {path} {" ".join(args)}'
    print(f"running '{args_string}'")
    
    try:
        result = subprocess.run(args_string, shell=True, capture_output=True, text=True)  

        return f'STDOUT: {result.stdout}\nSTDERR: {result.stderr}'   
    except Exception as e:
        return f"Error: executing Python file: {e}"
