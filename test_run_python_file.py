from functions.run_python_file import run_python_file


def test_main_no_args():
    """Test running main.py with no args - should print usage instructions."""
    result = run_python_file("calculator", "main.py")
    print('run_python_file("calculator", "main.py"):')
    print(result)
    print()


def test_main_with_expression():
    """Test running main.py with a math expression."""
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    print(result)
    print()


def test_run_tests():
    """Test running the calculator's test suite."""
    result = run_python_file("calculator", "tests.py")
    print('run_python_file("calculator", "tests.py"):')
    print(result)
    print()


def test_parent_directory_blocked():
    """Test that paths outside the working directory are blocked."""
    result = run_python_file("calculator", "../main.py")
    print('run_python_file("calculator", "../main.py"):')
    print(f"  {result}")
    assert result.startswith("Error:"), f"Expected error string, got: {result}"
    print()


def test_nonexistent_file():
    """Test that nonexistent files return an error."""
    result = run_python_file("calculator", "nonexistent.py")
    print('run_python_file("calculator", "nonexistent.py"):')
    print(f"  {result}")
    assert result.startswith("Error:"), f"Expected error string, got: {result}"
    print()


def test_non_python_file():
    """Test that non-.py files return an error."""
    result = run_python_file("calculator", "lorem.txt")
    print('run_python_file("calculator", "lorem.txt"):')
    print(f"  {result}")
    assert result.startswith("Error:"), f"Expected error string, got: {result}"
    print()


if __name__ == "__main__":
    test_main_no_args()
    test_main_with_expression()
    test_run_tests()
    test_parent_directory_blocked()
    test_nonexistent_file()
    test_non_python_file()