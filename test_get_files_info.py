from functions.get_files_info import get_files_info


def test_current_directory():
    """Test listing the current directory."""
    result = get_files_info("calculator", ".")
    print("get_files_info(\"calculator\", \".\"):")
    print("Result for current directory:")
    print(result)
    print()


def test_subdirectory():
    """Test listing a subdirectory."""
    result = get_files_info("calculator", "pkg")
    print("get_files_info(\"calculator\", \"pkg\"):")
    print("Result for 'pkg' directory:")
    print(result)
    print()


def test_absolute_path():
    """Test that absolute paths outside working directory are blocked."""
    result = get_files_info("calculator", "/bin")
    print("get_files_info(\"calculator\", \"/bin\"):")
    print("Result for '/bin' directory:")
    print(f"    {result}")
    print()


def test_parent_directory():
    """Test that parent directory paths are blocked."""
    result = get_files_info("calculator", "../")
    print("get_files_info(\"calculator\", \"../\"):")
    print("Result for '../' directory:")
    print(f"    {result}")
    print()


if __name__ == "__main__":
    test_current_directory()
    test_subdirectory()
    test_absolute_path()
    test_parent_directory()
