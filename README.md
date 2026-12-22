# Practice: Creating a Toy AI Agent

## Example Usage

Fix the toy calculator app in the `calculator` directory.

1. **Introduce the bug.** In `calculator/pkg/calculator.py`, change line 15 so the precedence of `+` is `3`. This makes addition bind tighter than `*` and `/`, breaking the order of operations.

2. **Ask the agent to fix it.** From the root directory, run:

   ```bash
   uv run main.py "Fix the bug: 3 + 7 * 2 shouldn't be 20." --verbose
   ```

## Sample Output

### Tool calls

```text
 - Calling function: get_files_info({'directory': '.'})
-> Result for current directory:
  - README.md: file_size=12bytes, is_dir=False
  - lorem.txt: file_size=28bytes, is_dir=False
  - tests.py: file_size=1433bytes, is_dir=False
  - main.py: file_size=748bytes, is_dir=False
  - pkg: file_size=192bytes, is_dir=True

 - Calling function: get_file_content({'file_path': 'main.py'})
-> (prints contents of calculator/main.py)

 - Calling function: get_files_info({'directory': 'pkg'})
-> Result for 'pkg' directory:
  - render.py: file_size=403bytes, is_dir=False
  - __pycache__: file_size=128bytes, is_dir=True
  - calculator.py: file_size=1956bytes, is_dir=False
  - morelorem.txt: file_size=26bytes, is_dir=False

 - Calling function: get_file_content({'file_path': 'pkg/calculator.py'})
-> (prints contents of calculator/pkg/calculator.py)

 - Calling function: write_file({'file_path': 'pkg/calculator.py', 'content': '[new file contents here]'})
-> Successfully wrote to "pkg/calculator.py" (1956 characters written)

 - Calling function: run_python_file({'file_path': 'main.py', 'args': ['3 + 7 * 2']})
-> STDOUT: {
  "expression": "3 + 7 * 2",
  "result": 17
}

 - Calling function: run_python_file({'file_path': 'main.py'})
-> STDOUT: Calculator App
Usage: python main.py "<expression>"
Example: python main.py "3 + 5"

 - Calling function: run_python_file({'file_path': 'main.py'})
-> STDOUT: Calculator App
Usage: python main.py "<expression>"
Example: python main.py "3 + 5"

 - Calling function: run_python_file({'file_path': 'main.py', 'args': ['10 - 5 + 2']})
-> STDOUT: {
  "expression": "10 - 5 + 2",
  "result": 7
}

 - Calling function: run_python_file({'file_path': 'main.py', 'args': ['3 * 4 / 2']})
-> STDOUT: {
  "expression": "3 * 4 / 2",
  "result": 6
}

 - Calling function: run_python_file({'file_path': 'main.py', 'args': ['10 + 5 * 2']})
-> STDOUT: {
  "expression": "10 + 5 * 2",
  "result": 20
}
```

### Final response

> User prompt: Fix the bug: 3 + 7 * 2 shouldn't be 20.
>
> Model: `nvidia/nemotron-3.5-lightning:free`
>
> Prompt tokens: 4004
>
> Response tokens: 335
>
> Response:
>
> **Bug identified and fixed.**
>
> In `pkg/calculator.py`, the `precedence` dictionary had:
>
> - `"+"`: 3 (high precedence)
> - `"*"`: 2 (lower precedence)
>
> This made addition bind tighter than multiplication, so `3 + 7 * 2` was evaluated as `(3 + 7) * 2 = 20` instead of the correct `3 + (7 * 2) = 17`.
>
> **Fix:** Swapped the precedence values so that `+` and `-` have lower precedence (1), and `*` and `/` have higher precedence (2).
>
> Now `3 + 7 * 2` correctly evaluates to **17**:
>
> ```json
> {
>   "expression": "3 + 7 * 2",
>   "result": 17
> }
> ```