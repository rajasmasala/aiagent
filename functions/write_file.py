import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes the given content to the specified filepath, overwriting if the file exists, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file to create or overwrite, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write or overwrite into the specifed file.",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    
    abs_path = os.path.abspath(os.path.join(working_directory, file_path))
    dir_abs_path = os.path.abspath(working_directory)

    if not dir_abs_path in abs_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        with open(abs_path, 'w') as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error:{format(str(e.args[0])).encode("utf-8")}"    