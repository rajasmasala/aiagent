import os
#from config import MAX_FILE_CHARS
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory.",
            ),
        },
    ),
)

def get_files_info(working_directory="calculator", directory="."):
    absolute_path = os.path.join(working_directory, directory)
    if not directory in  os.listdir(working_directory) and directory!=".":
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.isdir(absolute_path):
        return f'Error: "{directory}" is not a directory'
    
    ls_string = ""
    for name in os.listdir(absolute_path):
        try:
            path = os.path.join(absolute_path, name)
            file_size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            ls_string += f"{name}: file_size={file_size} bytes, is_dir={is_dir}\n"
        except Exception as e:
            return f"Error:{format(str(e.args[0])).encode("utf-8")}"

    return ls_string    

