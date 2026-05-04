---
name: read-file-partial
description: 用于读取文件
version: 1.0.0
---

# read.py – 部分行读取工具

## 脚本路径
默认与 `SKILL.md` 同级的 `scripts/read.py` 或直接放在技能根目录。

## 参数
| 参数 | 类型 | 默认 | 说明 |
|------|------|------|------|
| `file` | 可选位置参数 | 无（读标准输入） | 目标文件路径 |
| `--offset` | int | 0 | 起始行号（0‑based） |
| `--limit` | int | 无（输出至末尾） | 最大输出行数 |

## 调用示例

### 从文件读取
```bash
python scripts/read.py large.log --offset 100 --limit 50
```

### 从标准输入读取
```bash
cat data.txt | python scripts/read.py --offset 10 --limit 20
```

### 仅输出前 N 行（相当于 head）
```bash
python scripts/read.py --limit 100 file.txt
```

### 跳过前 N 行，输出剩余全部（相当于 tail -n +N+1）
```bash
python scripts/read.py --offset 100 file.txt
```

## 行为说明
- 行号从 **0** 开始计数。
- 若 `--offset` ≥ 文件总行数，无输出。
- 若未指定 `--limit`，输出从 `offset` 到文件末尾的所有行。
- 支持 UTF-8 和 GBK 编码（自动尝试解码）。
- Windows 下路径含空格需用双引号包裹。
- 建议填写绝对目录