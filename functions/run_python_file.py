import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        is_valid_target_dir = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        if not is_valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", target_file]
        if args:
            command.extend(args)

        result = subprocess.run(command, cwd=working_dir_abs, text=True, capture_output=True, timeout=30)

        output = ''
        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}"

        if not result.stderr and not result.stdout:
            output += f"No output produced"
        else:
            if result.stderr:
                output += f"STDERR: {result.stderr}"
            if result.stdout:
                output += f"STDOUT: {result.stdout}"

        return output
    except Exception as e:
        return f"Error: executing Python file: {e}"