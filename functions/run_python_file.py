import os.path
import subprocess
from google.genai import types

def run_python_file(working_directory,file_path,args=[]):
    abs_file_path = os.path.abspath(os.path.join(working_directory,file_path))
    abs_working_directory = os.path.abspath(working_directory)

    if not abs_file_path.startswith(abs_working_directory):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.exists(abs_file_path):
       return  f'Error: File "{file_path}" not found.'

    if not abs_file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    cmd = ['python', abs_file_path, *args]


    try:
        completed_process = subprocess.run(cmd, timeout=30, stdout=subprocess.PIPE, stderr=subprocess.PIPE, cwd=abs_working_directory)
        stdout = completed_process.stdout.decode()
        stderr = completed_process.stderr.decode()
        if not stdout and not stderr:
           return  "No output produced"

        if completed_process.returncode == 0:
            return f'STDOUT:{stdout} \nSTDERR:{stderr}'

        elif completed_process.returncode !=0:
            return f'Process exited with code {completed_process.returncode}'


    except Exception as e:
        return f"Error: executing Python file: {e}"





schema_run_python_file=types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python script that runs the specified python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the python file to execute which is relative to the working directory.",
            )
        }
    )
)





