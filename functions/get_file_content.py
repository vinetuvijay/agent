import os
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the full contents of a file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read"
            ),
        },
        required=["file_path"],
    ),
)


MAX_CHARS = 10000


def get_file_content(working_directory, file_path):
    try:
        # -----------------------------
        # Resolve safe absolute paths
        # -----------------------------
        working_dir_abs = os.path.abspath(working_directory)

        target_path = os.path.normpath(
            os.path.join(working_dir_abs, file_path)
        )

        # -----------------------------
        # SECURITY CHECK
        # -----------------------------
        if os.path.commonpath([working_dir_abs, target_path]) != working_dir_abs:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # -----------------------------
        # Must be a file
        # -----------------------------
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # -----------------------------
        # READ FILE (with truncation)
        # -----------------------------
        with open(target_path, "r", encoding="utf-8") as f:
            content = f.read(MAX_CHARS)

            extra_char = f.read(1)

            if extra_char:
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"