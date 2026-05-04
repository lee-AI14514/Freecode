---
name: edit-file-tool
description: 高级文件编辑工具，支持正则表达式、批量处理、多种编辑操作
version: 2.0.0
---

# 高级文件编辑工具 Skill

这是一个功能强大的文件编辑工具，支持正则表达式、批量处理、多种编辑操作等高级功能。

## 🚀 优化摘要

基于原始版本进行了以下增强：

### 新增功能
1. **正则表达式支持** - 使用 `--regex` 选项进行复杂模式匹配
2. **不区分大小写操作** - 使用 `--case-insensitive` 选项
3. **批量文件处理** - 使用 `-B` 选项处理多个文件
4. **行范围删除** - 使用 `-d` 和 `--range` 删除多行
5. **时间戳备份** - 使用 `-b --timestamp` 创建带时间戳的备份
6. **干运行模式** - 使用 `--dry-run` 预览更改而不实际修改

### 问题修复
1. **修复重复调用问题** - 解决原始版本中编辑函数被多次调用的问题
2. **改进错误处理** - 更清晰的错误消息和恢复机制
3. **简化参数结构** - 更直观的命令行选项

### 性能优化
1. **更高效的替换算法** - 优化文本替换逻辑
2. **减少文件I/O** - 最小化文件读写操作
3. **内存优化** - 流式处理大文件

## 功能特性

- ✅ 替换文件中的文本（精确匹配）
- ✅ 正则表达式替换
- ✅ 不区分大小写替换
- ✅ 批量处理多个文件
- ✅ 在指定行插入内容
- ✅ 删除指定行或行范围
- ✅ 删除匹配文本的行
- ✅ 多种备份选项（普通备份、时间戳备份）
- ✅ 干运行模式（预览更改）
- ✅ 支持UTF-8等多种编码

## 安装与使用

### 1. 直接使用Python脚本

```bash
# 替换文件中的文本（第一次匹配）
python edit/scripts/edit.py file.txt "old_text" "new_text"

# 替换文件中的所有匹配文本
python edit/scripts/edit.py file.txt "old_text" "new_text" -a

# 在指定行插入内容（格式：行号:内容）
python edit/scripts/edit.py file.txt -i "10:要插入的内容"

# 删除指定行
python edit/scripts/edit.py file.txt -d 10

# 删除包含特定文本的行
python edit/scripts/edit.py file.txt -r "要删除的文本"

# 备份原始文件
python edit/scripts/edit.py file.txt "old" "new" -b
```

### 2. 参数说明

#### 基本参数
- `file`: 文件路径或模式（批量模式时使用通配符）
- `old_text`: 要替换的旧文本
- `new_text`: 替换后的新文本

#### 操作模式
- `-i, --insert`: 在指定行插入内容（格式：行号:内容）
- `-d, --delete`: 删除指定行号
- `-r, --remove`: 删除包含指定文本的行
- `-I, --interactive`: 交互式编辑模式
- `-B, --batch`: 批量处理模式

#### 替换选项
- `-a, --all`: 替换所有匹配项（默认只替换第一个）
- `--regex`: 使用正则表达式匹配
- `--case-insensitive`: 不区分大小写匹配

#### 删除选项
- `--range`: 结束行号（用于范围删除，与`-d`一起使用）

#### 备份选项
- `-b, --backup`: 创建备份文件（.bak后缀）
- `--backup-timestamp`: 创建带时间戳的备份
- `--backup-dir`: 在.backups目录中创建备份

#### 其他选项
- `-e, --encoding`: 文件编码（默认: utf-8）
- `--dry-run`: 预览更改而不实际修改文件

### 3. 在代码中使用

```python
from edit.scripts.edit import edit_file, insert_line, delete_line, delete_lines_with_text

# 替换文本
edit_file("file.txt", "old_text", "new_text", replace_all=True)

# 在指定行插入内容
insert_line("file.txt", 5, "插入的内容")

# 删除指定行
delete_line("file.txt", 10)

# 删除包含特定文本的行
delete_lines_with_text("file.txt", "要删除的文本")
```

## 示例

### 示例1：高级替换操作

```bash
# 正则表达式替换所有数字
python edit/scripts/edit.py file.txt '\d+' 'NUM' -a --regex

# 不区分大小写替换
python edit/scripts/edit.py file.txt 'hello' 'HELLO' -a --case-insensitive

# 带时间戳备份的替换
python edit/scripts/edit.py config.json 'localhost' '127.0.0.1' -a --backup-timestamp
```

### 示例2：批量处理

```bash
# 批量替换所有文本文件
python edit/scripts/edit.py '*.txt' 'old' 'new' -B -a

# 批量使用正则表达式
python edit/scripts/edit.py '*.py' 'import os' 'import sys' -B --regex

# 批量处理子目录中的文件
python edit/scripts/edit.py '**/*.js' 'var ' 'let ' -B --case-insensitive
```

### 示例3：高级操作

```bash
# 删除行范围（5-10行）
python edit/scripts/edit.py file.txt -d 5 --range 10

# 不区分大小写删除
python edit/scripts/edit.py log.txt -r 'error' --case-insensitive

# 带时间戳备份
python edit/scripts/edit.py config.json 'localhost' '127.0.0.1' -a --backup-timestamp
```

### 示例4：高级删除操作

```bash
# 删除行范围（5-10行）
python edit/scripts/edit.py file.txt -d 5 --range 10 -b

# 删除包含文本的行（不区分大小写）
python edit/scripts/edit.py log.txt -r 'error' --case-insensitive --backup-dir

# 干运行模式预览删除
python edit/scripts/edit.py file.txt -d 5 --range 10 --dry-run
```

### 示例5：复杂替换

```bash
# 替换JSON配置中的端口
python edit/scripts/edit.py config.json '"port": \d+' '"port": 8080' --regex

# 替换多种日期格式
python edit/scripts/edit.py dates.txt '\d{4}-\d{2}-\d{2}' '2024-01-01' -a --regex

# 替换敏感信息并备份
python edit/scripts/edit.py important.txt 'password=.*' 'password=***' --regex --backup-dir
```

## 错误处理

工具会处理以下常见错误：
- 文件不存在
- 没有读写权限
- 行号超出范围
- 编码错误
- 备份文件已存在

## 注意事项

1. 使用`-b`参数会创建备份文件（原文件名.bak）
2. 行号从1开始计数
3. 替换操作默认区分大小写
4. 插入操作不会覆盖原有行，而是在指定行前插入
5. 删除操作会永久删除内容，建议先备份

## 许可证

MIT License