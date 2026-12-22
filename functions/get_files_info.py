import os

# Notice that, in the declaration for the LLM, we don't even mention the working_directory parameter of the function!
# We'll be passing that argument "from the outside," without the LLM agent knowing about it or being able to affect it.
schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

def get_files_info(working_directory: str, directory: str = '.') -> str:
    try:
        result = f'Result for {"current" if directory == '.' else f"'{directory}'"} directory:\n'

        # Check that the path to directory is inside the working_directory
        # This prevents the agent from reading in other sensitive files
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        is_valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if not is_valid_target_dir:
            return result + f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(target_dir):
            return result + f'    Error: "{directory}" is not a directory'

        for file_name in os.listdir(target_dir):
            full_path = os.path.join(target_dir, file_name)
            result += f"  - {file_name}: file_size={os.path.getsize(full_path)}bytes, is_dir={os.path.isdir(full_path)}\n"

        return result.rstrip()

    except Exception as error:
        return result + f"    Error: {error}"