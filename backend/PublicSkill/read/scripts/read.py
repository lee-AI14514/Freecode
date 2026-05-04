# read.py
import argparse
import sys
import os

def parse_args():
    parser = argparse.ArgumentParser(description="输出文件或标准输入的部分行 (Windows 兼容)")
    parser.add_argument("file", nargs="?", help="输入文件路径（省略则从标准输入读取）")
    parser.add_argument("--offset", type=int, default=0, help="起始行号（从0开始），默认0")
    parser.add_argument("--limit", type=int, help="最多输出的行数")
    return parser.parse_args()

def main():
    args = parse_args()
    offset = args.offset
    limit = args.limit

    if offset < 0:
        sys.stderr.write("错误：--offset 不能为负数\n")
        sys.exit(1)
    if limit is not None and limit < 0:
        sys.stderr.write("错误：--limit 不能为负数\n")
        sys.exit(1)

    # 确定输入流
    if args.file:
        # Windows 下显式指定 encoding='utf-8'，避免默认 gbk 导致乱码或崩溃
        # 如果文件是 gbk 编码，可以将 'utf-8' 改为 'gbk' 或使用自动检测
        try:
            f = open(args.file, "r", encoding="utf-8")
        except UnicodeDecodeError:
            # 尝试用系统默认编码（Windows 通常为 gbk）再读一次
            try:
                f = open(args.file, "r", encoding="gbk")
            except Exception as e:
                sys.stderr.write(f"无法以 UTF-8 或 GBK 解码文件 {args.file}: {e}\n")
                sys.exit(1)
        except Exception as e:
            sys.stderr.write(f"无法打开文件 {args.file}: {e}\n")
            sys.exit(1)
    else:
        # 标准输入：使用二进制模式读取后按行解码，避免 Windows 管道编码问题
        # 这里直接使用 sys.stdin.buffer，手动解码
        f = sys.stdin.buffer

    # 逐行处理
    try:
        line_num = 0
        output_count = 0
        # 统一按行迭代：如果是文本流直接迭代，如果是 bytes 流则按行解码
        if args.file:
            lines = f
        else:
            # 标准输入：将 bytes 解码为 str，假设输入为 utf-8
            lines = (line.decode("utf-8", errors="replace") for line in f)

        for line in lines:
            if line_num < offset:
                line_num += 1
                continue
            sys.stdout.write(line)
            output_count += 1
            if limit is not None and output_count >= limit:
                break
            line_num += 1
    except KeyboardInterrupt:
        sys.exit(130)
    finally:
        if args.file:
            f.close()

if __name__ == "__main__":
    main()