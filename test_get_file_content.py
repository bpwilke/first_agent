from functions.get_file_content import get_file_content, MAX_CHARS


def test_lorem_truncation():
    """Test that lorem.txt is read and truncated correctly."""
    result = get_file_content("calculator", "lorem.txt")
    print('get_file_content("calculator", "lorem.txt"):')
    assert len(result) > MAX_CHARS, f"Expected content longer than {MAX_CHARS} chars"
    truncation_msg = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'
    assert result.endswith(truncation_msg), f"Expected truncation message at end, got: {result[-100:]}"
    print(f"  Content length: {len(result)} characters")
    print(f"  Ends with truncation message: True")
    print()


def test_main_py():
    """Test reading main.py."""
    result = get_file_content("calculator", "main.py")
    print('get_file_content("calculator", "main.py"):')
    print(result)
    print()


def test_calculator_py():
    """Test reading pkg/calculator.py."""
    result = get_file_content("calculator", "pkg/calculator.py")
    print('get_file_content("calculator", "pkg/calculator.py"):')
    print(result)
    print()


def test_absolute_path_blocked():
    """Test that absolute paths outside working directory are blocked."""
    result = get_file_content("calculator", "/bin/cat")
    print('get_file_content("calculator", "/bin/cat"):')
    print(f"  {result}")
    assert result.startswith("Error:"), f"Expected error string, got: {result}"
    print()


def test_nonexistent_file():
    """Test that missing files return an error."""
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print('get_file_content("calculator", "pkg/does_not_exist.py"):')
    print(f"  {result}")
    assert result.startswith("Error:"), f"Expected error string, got: {result}"
    print()


if __name__ == "__main__":
    test_lorem_truncation()
    test_main_py()
    test_calculator_py()
    test_absolute_path_blocked()
    test_nonexistent_file()
