import os
from config import MAX_FILE_CHARS
#MAX_FILE_CHARS = 10000
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Returns the contents of the file at the specified filepath, which must be within the given working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to parse and return as a string, relative to the working directory.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    
    abs_path = os.path.abspath(os.path.join(working_directory, file_path))
    dir_abspath = os.path.abspath(working_directory)

    if not dir_abspath in abs_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    

    if not os.path.isfile(os.path.join(working_directory, file_path)):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(os.path.join(working_directory, file_path), 'a+') as f:
            #truncate = False
            #f.seek(0)
            if os.path.getsize(os.path.join(working_directory, file_path)) > MAX_FILE_CHARS:
                f.truncate(MAX_FILE_CHARS)
                f.write(f'\n[...File "{file_path}" truncated at 10000 characters].')
                
            f.seek(0)
            filestring = f.read()
            return filestring
    except Exception as e:
        return f"Error:{format(str(e.args[0])).encode("utf-8")}"

    