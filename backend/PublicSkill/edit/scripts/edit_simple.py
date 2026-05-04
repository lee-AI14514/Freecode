#!/usr/bin/env python3
"""
简化的edit工具，只包含基本功能
"""

import os
import sys
import argparse

call_count = 0


def edit_file_simple(file_path, old_text, new_text, replace_all=False):
    global call_count
    call_count += 1
    print(
        f"CALL #{call_count}: edit_file_simple('{file_path}', '{old_text}', '{new_text}', all={replace_all})"
    )

    # 读取文件
    try:
        with open(file_path, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        return False

    modified = False
    new_lines = []

    for line in lines:
        if old_text in line:
            modified = True
            if replace_all:
                new_line = line.replace(old_text, new_text)
            else:
                new_line = line.replace(old_text, new_text, 1)
                replace_all = True  # 只替换第一个
            new_lines.append(new_line)
        else:
            new_lines.append(line)

    if not modified:
        print(f"Warning: Text '{old_text}' not found")
        return False

    # 写入文件
    try:
        with open(file_path, "w") as f:
            f.writelines(new_lines)
    except Exception as e:
        print(f"Error: Failed to write file: {e}")
        return False

    print(f"Successfully replaced text: '{old_text}' -> '{new_text}'")
    return True


def main_simple():
    parser = argparse.ArgumentParser(description="Simple file edit tool")
    parser.add_argument("file", help="File path")
    parser.add_argument("old_text", help="Old text to replace")
    parser.add_argument("new_text", help="New text to replace with")
    parser.add_argument("-a", "--all", action="store_true", help="Replace all matches")

    args = parser.parse_args()

    # 检查文件是否存在
    if not os.path.exists(args.file):
        print(f"Error: File does not exist: {args.file}")
        sys.exit(1)

    # 调用编辑函数
    success = edit_file_simple(args.file, args.old_text, args.new_text, args.all)

    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main_simple()
