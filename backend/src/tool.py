"""
用法: python tool.py <folder_path>
功能: 输出 <folder_path>/SKILL.md 的文件内容
"""

import sys
import os
from pathlib import Path

def main():
    # 检查命令行参数数量
    if len(sys.argv) != 2:
        print("错误：请提供一个文件夹路径作为参数", file=sys.stderr)
        print(f"用法: {sys.argv[0]} <folder_path>", file=sys.stderr)
        sys.exit(1)

    folder_path = sys.argv[1]
    skill_md_path = Path(folder_path) / "SKILL.md"

    # 检查文件是否存在
    if not skill_md_path.is_file():
        print(f"错误：文件不存在 - {skill_md_path}", file=sys.stderr)
        sys.exit(1)

    # 尝试读取并输出文件内容
    try:
        content = skill_md_path.read_text(encoding='utf-8')
        print(content, end='')  # 原样输出，不额外添加换行
    except Exception as e:
        print(f"错误：读取文件失败 - {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()