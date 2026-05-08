import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
name="write_file",
description="Creates or overwrites a file with provided content",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="Path of file to write"
        ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="Text content to write into the file"
        ),
    },
    required=["file_path", "content"],
),
)

def write_file(working_directory, file_path, content):
    try:
        # Get absolute paths
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Normalize paths
        abs_working_dir = os.path.normpath(abs_working_dir)
        abs_file_path = os.path.normpath(abs_file_path)

        # Ensure file is inside working directory
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        # Check if path is a directory
        if os.path.isdir(abs_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        # Ensure parent directories exist
        parent_dir = os.path.dirname(abs_file_path)
        os.makedirs(parent_dir, exist_ok=True)

        # Write file
        with open(abs_file_path, "w", encoding="utf-8") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {str(e)}"


