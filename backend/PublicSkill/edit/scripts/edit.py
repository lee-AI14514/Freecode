#!/usr/bin/env python3
"""
高级文件编辑工具 - 最终修复版本
包含所有功能：替换、插入、删除、批量处理、交互式编辑等
"""

import os
import sys
import argparse
import re
import glob
import shutil
from datetime import datetime

# ==================== 核心编辑函数 ====================


def edit_file(
    file_path,
    old_text,
    new_text,
    replace_all=False,
    backup=False,
    encoding="utf-8",
    regex=False,
    case_sensitive=True,
    backup_with_timestamp=False,
    backup_in_dir=False,
):
    """
    替换文件中的文本

    Args:
        file_path: 文件路径
        old_text: 要替换的旧文本
        new_text: 替换后的新文本
        replace_all: 是否替换所有匹配项
        backup: 是否创建备份
        encoding: 文件编码
        regex: 是否使用正则表达式
        case_sensitive: 是否区分大小写
        backup_with_timestamp: 是否使用时间戳备份
        backup_in_dir: 是否在目录中备份
    """
    # 备份处理
    if backup:
        if backup_in_dir:
            # 在.backups目录中创建备份
            backup_dir = os.path.join(os.path.dirname(file_path), ".backups")
            os.makedirs(backup_dir, exist_ok=True)
            filename = os.path.basename(file_path)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = os.path.join(backup_dir, f"{filename}.{timestamp}.bak")
        elif backup_with_timestamp:
            # 带时间戳的备份
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_path = f"{file_path}.{timestamp}.bak"
        else:
            # 普通备份
            backup_path = f"{file_path}.bak"

        try:
            shutil.copy2(file_path, backup_path)
            print(f"Created backup: {backup_path}")
        except Exception as e:
            print(f"Warning: Failed to create backup: {e}")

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

    # 处理每一行
    for line in lines:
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

    print(f"Successfully replaced: '{old_text}' -> '{new_text}'")
    print(f"Total replacements: {total_replacements}")

    if regex:
        print("Mode: Regular expression")
    elif not case_sensitive:
        print("Mode: Case-insensitive")

    return True


# ==================== 批量处理函数 ====================


def batch_edit_files(file_pattern, old_text, new_text, **kwargs):
    """
    批量编辑多个文件
    """
    files = glob.glob(file_pattern, recursive=True)
    if not files:
        print(f"No files found: {file_pattern}")
        return False

    print(f"Found {len(files)} file(s)")

    success_count = 0
    for i, file_path in enumerate(files, 1):
        print(f"\n[{i}/{len(files)}] Processing: {file_path}")
        if edit_file(file_path, old_text, new_text, **kwargs):
            success_count += 1

    print(f"\nBatch complete: {success_count}/{len(files)} successful")
    return success_count > 0


# ==================== 插入函数 ====================


def create_backup(file_path, backup_type="simple"):
    """创建备份文件"""
    if backup_type == "dir":
        # 在.backups目录中创建备份
        backup_dir = os.path.join(os.path.dirname(file_path), ".backups")
        os.makedirs(backup_dir, exist_ok=True)
        filename = os.path.basename(file_path)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = os.path.join(backup_dir, f"{filename}.{timestamp}.bak")
    elif backup_type == "timestamp":
        # 带时间戳的备份
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_path = f"{file_path}.{timestamp}.bak"
    else:
        # 普通备份
        backup_path = f"{file_path}.bak"

    try:
        shutil.copy2(file_path, backup_path)
        print(f"Created backup: {backup_path}")
        return True
    except Exception as e:
        print(f"Warning: Failed to create backup: {e}")
        return False


def insert_line(
    file_path,
    line_number,
    content,
    backup=False,
    encoding="utf-8",
    backup_type="simple",
):
    """
    在指定行插入内容
    """
    if backup:
        if not create_backup(file_path, backup_type):
            # 备份失败，但继续操作
            pass

    try:
        with open(file_path, "r", encoding=encoding) as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error reading file: {e}")
        return False

    if line_number < 1 or line_number > len(lines) + 1:
        print(f"Error: Line number {line_number} out of range")
        return False

    lines.insert(line_number - 1, content + "\n")

    try:
        with open(file_path, "w", encoding=encoding) as f:
            f.writelines(lines)
    except Exception as e:
        print(f"Error writing file: {e}")
        return False

    print(f"Inserted at line {line_number}")
    return True


# ==================== 删除函数 ====================


def delete_line(
    file_path,
    line_number,
    backup=False,
    encoding="utf-8",
    line_range=None,
    backup_type="simple",
):
    """
    删除指定行或行范围
    """
    if backup:
        if not create_backup(file_path, backup_type):
            # 备份失败，但继续操作
            pass

    try:
        with open(file_path, "r", encoding=encoding) as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error reading file: {e}")
        return False

    if line_range:
        # 删除行范围
        start, end = line_number, line_range
        if start < 1 or end > len(lines) or start > end:
            print(f"Error: Range {start}-{end} out of range")
            return False

        del lines[start - 1 : end]
        print(f"Deleted lines {start}-{end}")
    else:
        # 删除单行
        if line_number < 1 or line_number > len(lines):
            print(f"Error: Line {line_number} out of range")
            return False

        deleted = lines.pop(line_number - 1)
        print(f"Deleted line {line_number}: {deleted.strip()}")

    try:
        with open(file_path, "w", encoding=encoding) as f:
            f.writelines(lines)
    except Exception as e:
        print(f"Error writing file: {e}")
        return False

    return True


def delete_lines_with_text(
    file_path,
    text,
    backup=False,
    encoding="utf-8",
    case_sensitive=True,
    backup_type="simple",
):
    """
    删除包含指定文本的行
    """
    if backup:
        if not create_backup(file_path, backup_type):
            # 备份失败，但继续操作
            pass

    try:
        with open(file_path, "r", encoding=encoding) as f:
            lines = f.readlines()
    except Exception as e:
        print(f"Error reading file: {e}")
        return False

    new_lines = []
    deleted_count = 0

    for line in lines:
        if case_sensitive:
            if text in line:
                deleted_count += 1
                continue
        else:
            if text.lower() in line.lower():
                deleted_count += 1
                continue
        new_lines.append(line)

    if deleted_count == 0:
        print(f"No lines found containing '{text}'")
        return False

    try:
        with open(file_path, "w", encoding=encoding) as f:
            f.writelines(new_lines)
    except Exception as e:
        print(f"Error writing file: {e}")
        return False

    print(f"Deleted {deleted_count} line(s) containing '{text}'")
    return True


# ==================== 主函数 ====================


def main():
    parser = argparse.ArgumentParser(
        description="Advanced file editing tool with regex, batch processing, and more"
    )

    # 基本参数
    parser.add_argument("file", help="File path or pattern (for batch mode)")
    parser.add_argument("old_text", nargs="?", help="Old text to replace")
    parser.add_argument("new_text", nargs="?", help="New text to replace with")

    # 操作模式
    mode_group = parser.add_mutually_exclusive_group()
    mode_group.add_argument(
        "-i", "--insert", help="Insert at line (format: line:content)"
    )
    mode_group.add_argument("-d", "--delete", type=int, help="Delete line number")
    mode_group.add_argument("-r", "--remove", help="Delete lines containing text")
    mode_group.add_argument(
        "-I", "--interactive", action="store_true", help="Interactive edit mode"
    )
    mode_group.add_argument("-B", "--batch", action="store_true", help="Batch mode")

    # 替换选项
    parser.add_argument("-a", "--all", action="store_true", help="Replace all matches")
    parser.add_argument("--regex", action="store_true", help="Use regular expressions")
    parser.add_argument(
        "--case-insensitive", action="store_true", help="Case-insensitive"
    )

    # 删除选项
    parser.add_argument("--range", type=int, help="End line for range deletion")

    # 备份选项
    backup_group = parser.add_mutually_exclusive_group()
    backup_group.add_argument(
        "-b", "--backup", action="store_true", help="Create backup file (.bak)"
    )
    backup_group.add_argument(
        "--backup-timestamp", action="store_true", help="Create backup with timestamp"
    )
    backup_group.add_argument(
        "--backup-dir", action="store_true", help="Create backup in .backups directory"
    )

    # 其他选项
    parser.add_argument("-e", "--encoding", default="utf-8", help="File encoding")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes only")

    args = parser.parse_args()

    # 检查文件是否存在（非批量模式）
    if not args.batch and args.file and not glob.glob(args.file):
        print(f"Error: File not found: {args.file}")
        sys.exit(1)

    success = False

    # 确定备份类型
    backup_type = "simple"
    if args.backup:
        backup_type = "simple"
    elif args.backup_timestamp:
        backup_type = "timestamp"
    elif args.backup_dir:
        backup_type = "dir"

    # 交互式模式
    if args.interactive:
        print("Interactive mode is not yet implemented in this version.")
        print("Please use individual commands instead.")
        print("Example commands:")
        print("  edit.py file.txt -i '3:new content'  # Insert line")
        print("  edit.py file.txt -d 5                # Delete line")
        print("  edit.py file.txt old new -a          # Replace text")
        success = False

    # 插入模式
    elif args.insert:
        try:
            line_str, content = args.insert.split(":", 1)
            line_num = int(line_str)
            success = insert_line(
                args.file,
                line_num,
                content,
                backup=(args.backup or args.backup_timestamp or args.backup_dir),
                encoding=args.encoding,
                backup_type=backup_type,
            )
        except ValueError:
            print("Error: Format should be 'line:content'")
            sys.exit(1)

    # 删除行模式
    elif args.delete is not None:
        success = delete_line(
            args.file,
            args.delete,
            backup=(args.backup or args.backup_timestamp or args.backup_dir),
            encoding=args.encoding,
            line_range=args.range,
            backup_type=backup_type,
        )

    # 删除包含文本的行模式
    elif args.remove:
        success = delete_lines_with_text(
            args.file,
            args.remove,
            backup=(args.backup or args.backup_timestamp or args.backup_dir),
            encoding=args.encoding,
            case_sensitive=not args.case_insensitive,
            backup_type=backup_type,
        )

    # 批量替换模式
    elif args.batch and args.old_text and args.new_text:
        if args.dry_run:
            files = glob.glob(args.file, recursive=True)
            print(f"DRY RUN: Would process {len(files)} file(s)")
            for f in files:
                print(f"  {f}")
            success = True
        else:
            kwargs = {
                "replace_all": args.all,
                "backup": (args.backup or args.backup_timestamp or args.backup_dir),
                "encoding": args.encoding,
                "regex": args.regex,
                "case_sensitive": not args.case_insensitive,
                "backup_with_timestamp": args.backup_timestamp,
                "backup_in_dir": args.backup_dir,
            }
            success = batch_edit_files(
                args.file, args.old_text, args.new_text, **kwargs
            )

    # 普通替换模式
    elif args.old_text and args.new_text:
        if args.dry_run:
            print(f"DRY RUN: Would replace '{args.old_text}' with '{args.new_text}'")
            if args.regex:
                print("Using regular expressions")
            if args.case_insensitive:
                print("Case-insensitive")
            if args.all:
                print("Replacing all matches")
            success = True
        else:
            success = edit_file(
                args.file,
                args.old_text,
                args.new_text,
                replace_all=args.all,
                backup=(args.backup or args.backup_timestamp or args.backup_dir),
                encoding=args.encoding,
                regex=args.regex,
                case_sensitive=not args.case_insensitive,
                backup_with_timestamp=args.backup_timestamp,
                backup_in_dir=args.backup_dir,
            )

    # 无操作指定
    else:
        print("Error: No operation specified")
        print("\nExamples:")
        print("  Replace text:      edit.py file.txt old new")
        print("  Replace all:       edit.py file.txt old new -a")
        print("  With regex:        edit.py file.txt '\\d+' 'NUM' --regex")
        print("  Insert line:       edit.py file.txt -i '3:new content'")
        print("  Delete line:       edit.py file.txt -d 5")
        print("  Delete range:      edit.py file.txt -d 5 --range 10")
        print("  Remove lines:      edit.py file.txt -r 'text'")
        print("  Batch replace:     edit.py '*.txt' old new -B")
        print("  Case-insensitive:  edit.py file.txt old new --case-insensitive")
        print("  With backup:       edit.py file.txt old new -b")
        sys.exit(1)

    if not success:
        sys.exit(1)


if __name__ == "__main__":
    main()
