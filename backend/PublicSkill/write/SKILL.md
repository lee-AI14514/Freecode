---
name: file-writer
description: 将内容写入指定文件的命令行工具
version: 1.0.0
author: system
---

# file_writer 使用说明

## 语法
python write.py "<文件路径>" "<写入内容>"

## 示例
python write.py "output.txt" "Hello"
python write.py "logs/app.log" "启动成功"
python write.py "C:\Users\note.txt" "备忘"

## 说明
- 文件不存在自动创建，存在则覆盖
- 父目录不存在自动递归创建
- 编码 UTF-8，内容原样写入
- 参数含空格必须加引号

## 常见错误
| 提示 | 原因 | 解决 |
|------|------|------|
| 参数不足 | 缺少路径或内容 | 补全参数 |
| 路径含非法字符 | Windows 下含 < > " \| ? * | 修正路径 |
| 目标是目录 | 路径指向文件夹 | 改为具体文件名 |
| 没有写入权限 | 无权限 | 用管理员运行或换路径 |
| 磁盘空间不足 | 磁盘已满 | 清理后重试 |