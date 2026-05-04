#!/usr/bin/env python3
"""
edit skill 示例使用
"""

import os
import tempfile
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scripts.edit import edit_file, insert_line, delete_line, delete_lines_with_text


def create_test_file():
    """Create test file"""
    content = """# Test file
Line 1 content
Line 2 content
Line 3 content
Line 4 content
Line 5 content
"""

    # 创建临时文件
    fd, temp_path = tempfile.mkstemp(suffix=".txt", text=True)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(content)

    return temp_path


def main():
    print("=== edit skill example usage ===\n")

    # Create test file
    test_file = create_test_file()
    print(f"Created test file: {test_file}")

    # Show original content
    with open(test_file, "r", encoding="utf-8") as f:
        print("Original content:")
        print("-" * 40)
        print(f.read())
        print("-" * 40)
        print(f.read())
        print("-" * 40)

    try:
        # Example 1: Replace text
        print("\n1. Replace text example:")
        edit_file(test_file, "content", "text", replace_all=True)

        with open(test_file, "r", encoding="utf-8") as f:
            print("Content after replacement:")
            print("-" * 40)
            print(f.read())
            print("-" * 40)

        # Example 2: Insert line
        print("\n2. Insert line example:")
        insert_line(test_file, 3, "Inserted new line")

        with open(test_file, "r", encoding="utf-8") as f:
            print("Content after insertion:")
            print("-" * 40)
            print(f.read())
            print("-" * 40)

        # Example 3: Delete line
        print("\n3. Delete line example:")
        delete_line(test_file, 2)

        with open(test_file, "r", encoding="utf-8") as f:
            print("Content after deletion:")
            print("-" * 40)
            print(f.read())
            print("-" * 40)

        # Example 4: Delete lines containing text
        print("\n4. Delete lines containing text example:")
        # First add some lines with specific text
        with open(test_file, "a", encoding="utf-8") as f:
            f.write("\nLine to delete 1\n")
            f.write("Line to keep\n")
            f.write("Line to delete 2\n")

        print("File after adding content:")
        with open(test_file, "r", encoding="utf-8") as f:
            print("-" * 40)
            print(f.read())
            print("-" * 40)

        delete_lines_with_text(test_file, "to delete")

        print("Final content after deletion:")
        with open(test_file, "r", encoding="utf-8") as f:
            print("-" * 40)
            print(f.read())
            print("-" * 40)

    finally:
        # Clean up temporary file
        os.unlink(test_file)
        print(f"\nDeleted test file: {test_file}")


if __name__ == "__main__":
    main()
