#!/usr/bin/env python3
"""
修复的edit工具
"""

import os
import sys
import argparse
import re
import glob

call_count = 0


def edit_file_fixed(
    file_path,
    old_text,
    new_text,
    replace_all=False,
    regex=False,
    case_sensitive=True,
    encoding="utf-8",
):
    global call_count
    call_count += 1
    print(f"\n=== EDIT_FILE CALL #{call_count} ===")
    print(f"file={file_path}, old='{old_text}', new='{new_text}'")
    print(f"replace_all={replace_all}, regex={regex}, case_sensitive={case_sensitive}")

    # 读取文件
    try:
        with open(file_path, "r", encoding=encoding) as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error reading file: {e}")
        return False

    modified = False
    new_lines = []
    total_replacements = 0

    for line_num, line in enumerate(lines, 1):
        original_line = line

        if regex:
            # 正则表达式替换
            flags = 0 if case_sensitive else re.IGNORECASE
            if replace_all:
                new_line, count = re.subn(old_text, new_text, line, flags=flags)
            else:
                new_line, count = re.subn(
                    old_text, new_text, line, count=1, flags=flags
                )

            if count > 0:
                modified = True
                total_replacements += count
                print(f"  Line {line_num}: regex replaced {count} time(s)")
        else:
            # 普通文本替换
            if case_sensitive:
                # 区分大小写
                if replace_all:
                    new_line = line.replace(old_text, new_text)
                    count = line.count(old_text)
                else:
                    new_line = line.replace(old_text, new_text, 1)
                    count = 1 if old_text in line else 0
            else:
                # 不区分大小写
                pattern = re.compile(re.escape(old_text), re.IGNORECASE)
                if replace_all:
                    new_line = pattern.sub(new_text, line)
                    count = len(pattern.findall(line))
                else:
                    new_line = pattern.sub(new_text, line, count=1)
                    count = 1 if pattern.search(line) else 0

            if count > 0:
                modified = True
                total_replacements += count
                print(f"  Line {line_num}: replaced {count} time(s)")

        new_lines.append(new_line)

    if not modified:
        print(f"Warning: Text '{old_text}' not found")
        return False

    # 写入文件
    try:
        with open(file_path, "w", encoding=encoding) as f:
            f.writelines(new_lines)
    except Exception as e:
        print(f"Error writing file: {e}")
        return False

    print(f"Successfully replaced text: '{old_text}' -> '{new_text}'")
    print(f"Total replacements: {total_replacements}")
    return True


def main_fixed():
    parser = argparse.ArgumentParser(description="Fixed file edit tool")
    parser.add_argument("file", help="File path")
    parser.add_argument("old_text", help="Old text to replace")
    parser.add_argument("new_text", help="New text to replace with")
    parser.add_argument("-a", "--all", action="store_true", help="Replace all matches")
    parser.add_argument("--regex", action="store_true", help="Use regular expressions")
    parser.add_argument(
        "--case-insensitive", action="store_true", help="Case-insensitive matching"
    )
    parser.add_argument("-e", "--encoding", default="utf-8", help="File encoding")

    args = parser.parse_args()

    # 检查文件是否存在
    if not os.path.exists(args.file):
        print(f"Error: File does not exist: {args.file}")
        sys.exit(1)

    # 重置调用计数
    global call_count
    call_count = 0

    # 调用编辑函数
    success = edit_file_fixed(
        args.file,
        args.old_text,
        args.new_text,
        replace_all=args.all,
        regex=args.regex,
        case_sensitive=not args.case_insensitive,
        encoding=args.encoding,
    )

    print(f"\n=== FINAL RESULT ===")
    print(f"Function called {call_count} time(s)")
    print(f"Success: {success}")

    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main_fixed()
