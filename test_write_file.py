from functions.write_file import write_file


def test_overwrite_existing_file():
    """Test overwriting an existing file."""
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print('write_file("calculator", "lorem.txt", "wait, this isn\'t lorem ipsum"):')
    print(f"  {result}")
    print()


def test_write_to_subdirectory():
    """Test writing a new file inside an existing subdirectory."""
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print('write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"):')
    print(f"  {result}")
    print()


def test_absolute_path_blocked():
    """Test that writing to an absolute path outside working directory is blocked."""
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print('write_file("calculator", "/tmp/temp.txt", "this should not be allowed"):')
    print(f"  {result}")
    assert result.startswith("Error:"), f"Expected error string, got: {result}"
    print()


if __name__ == "__main__":
    test_overwrite_existing_file()
    test_write_to_subdirectory()
    test_absolute_path_blocked()