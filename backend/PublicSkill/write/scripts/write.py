import sys
import os
import errno
import traceback


def parse_args():
    """解析并验证命令行参数"""
    if len(sys.argv) < 3:
        print("❌ 参数不足！")
        print("📖 用法: python file_writer.py <文件路径> <写入内容>")
        print("📌 示例: python file_writer.py output.txt \"Hello, World!\"")
        sys.exit(1)

    file_path = sys.argv[1].strip()
    write_content = sys.argv[2]  # 保留原始内容，不做 strip

    if not file_path:
        print("❌ 错误：文件路径不能为空字符串！")
        sys.exit(1)

    return file_path, write_content


def validate_path(file_path):
    """校验路径合法性"""
    # 检查路径中是否含有非法字符（Windows 限制）
    if os.name == "nt":
        illegal_chars = set('<>"|?*')
        # 冒号只允许出现在盘符位置（如 C:）
        path_to_check = file_path[2:] if len(file_path) > 1 and file_path[1] == ":" else file_path
        if any(c in illegal_chars for c in path_to_check):
            print(f"❌ 错误：路径包含非法字符（< > \" | ? *）：{file_path}")
            sys.exit(1)

    # 路径不能以路径分隔符结尾（说明指向的是目录而非文件）
    if file_path.endswith(os.sep) or file_path.endswith("/"):
        print(f"❌ 错误：路径以分隔符结尾，看起来是一个目录而非文件：{file_path}")
        sys.exit(1)

    # 单个文件名长度检查（部分系统限制 255 字节）
    file_name = os.path.basename(file_path)
    if not file_name:
        print(f"❌ 错误：无法从路径中解析出文件名：{file_path}")
        sys.exit(1)
    if len(file_name.encode("utf-8")) > 255:
        print(f"❌ 错误：文件名过长（超过255字节）：{file_name}")
        sys.exit(1)


def ensure_directory(file_path):
    """确保父目录存在，不存在则递归创建"""
    parent_dir = os.path.dirname(os.path.abspath(file_path))
    if parent_dir and not os.path.exists(parent_dir):
        try:
            os.makedirs(parent_dir, exist_ok=True)
            print(f"📁 已自动创建目录：{parent_dir}")
        except PermissionError:
            print(f"❌ 错误：没有权限创建目录：{parent_dir}")
            sys.exit(1)
        except OSError as e:
            print(f"❌ 错误：创建目录失败：{parent_dir}\n   原因：{e}")
            sys.exit(1)


def check_target_is_not_directory(file_path):
    """确保目标路径不是一个已存在的目录"""
    if os.path.isdir(file_path):
        print(f"❌ 错误：目标路径是一个已存在的目录，无法写入文件：{file_path}")
        sys.exit(1)


def write_file(file_path, content):
    """执行写入操作，返回是否为新建文件"""
    abs_path = os.path.abspath(file_path)
    is_new_file = not os.path.exists(abs_path)

    try:
        with open(abs_path, "w", encoding="utf-8") as f:
            f.write(content)
        return is_new_file, abs_path

    except PermissionError:
        print(f"❌ 错误：没有写入权限：{abs_path}")
        sys.exit(1)
    except IsADirectoryError:
        print(f"❌ 错误：目标是一个目录，不是文件：{abs_path}")
        sys.exit(1)
    except OSError as e:
        if e.errno == errno.ENOSPC:
            print(f"❌ 错误：磁盘空间不足，无法写入文件：{abs_path}")
        elif e.errno == errno.EROFS:
            print(f"❌ 错误：目标位于只读文件系统，无法写入：{abs_path}")
        else:
            print(f"❌ 错误：写入文件时发生 OS 错误（errno={e.errno}）：{e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 未知错误：{e}")
        traceback.print_exc()
        sys.exit(1)


def main():
    # 1. 解析参数
    file_path, content = parse_args()

    # 2. 校验路径格式
    validate_path(file_path)

    # 3. 检查目标不是目录
    check_target_is_not_directory(file_path)

    # 4. 确保父目录存在
    ensure_directory(file_path)

    # 5. 写入文件
    is_new, abs_path = write_file(file_path, content)

    # 6. 输出结果
    action = "✅ 文件已创建并写入" if is_new else "✅ 文件已覆盖写入"
    print(f"{action}：{abs_path}")
    print(f"📝 写入字节数：{len(content.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
