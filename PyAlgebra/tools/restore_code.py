#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import argparse

def restore_files(merged_file_path: str, output_dir: str):
	"""
	解析合并的文本文件，并恢复为原始的目录结构和独立文件。
	"""
	if not os.path.exists(merged_file_path):
		print(f"❌ 错误: 找不到文件 '{merged_file_path}'")
		return

	with open(merged_file_path, 'r', encoding='utf-8') as f:
		lines = f.readlines()

	current_file = None
	is_reading = False
	content_lines = []

	# 正则表达式：用于清理文件路径行
	# 支持格式: "[src/main.py]", "FILE: src/main.py", 或纯文本 "src/main.py"
	path_cleaner = re.compile(r'^(?:FILE:\s*|\[)?(.*?)(?:\])?$')

	print(f"🔍 开始解析合并文件: {merged_file_path}")
	print(f"📂 输出目录: {os.path.abspath(output_dir)}\n")

	for i, line in enumerate(lines):
		stripped = line.strip()

		# 检测到代码块开始 (例如: ```python 或 ```)
		if stripped.startswith('```') and not is_reading:
			# 向上回溯，寻找最近的一个非空且非注释的行作为文件路径
			path_line = ""
			for j in range(i - 1, -1, -1):
				prev_line = lines[j].strip()
				if prev_line and not prev_line.startswith('#') and not prev_line.startswith('='):
					path_line = prev_line
					break

			if path_line:
				match = path_cleaner.match(path_line)
				if match:
					# 移除路径开头的斜杠，防止 os.path.join 将其识别为绝对路径而忽略 output_dir
					current_file = match.group(1).strip().lstrip('/\\')
					is_reading = True
					content_lines = []
					continue

		# 检测到代码块结束 (严格匹配 ```)
		elif stripped == '```' and is_reading:
			is_reading = False
			if current_file:
				# 拼接完整路径并自动创建多级目录
				save_path = os.path.join(output_dir, current_file)
				os.makedirs(os.path.dirname(save_path), exist_ok=True)

				# 写入文件
				with open(save_path, 'w', encoding='utf-8') as out_f:
					out_f.writelines(content_lines)

				print(f"✅ 成功恢复: {current_file}")
			current_file = None
			continue

		# 如果处于读取状态，则收集文件内容
		if is_reading:
			content_lines.append(line)

	print("\n🎉 所有文件恢复完毕！")

if __name__ == "__main__":
	import sys

	parser = argparse.ArgumentParser(description="将合并的源码文本文件还原为原始目录结构。")
	parser.add_argument("merged_file", help="合并的文本文件路径 (例如: cas_all_in_one.txt)")
	parser.add_argument("-o", "--output", default="./restored_code", help="输出目录路径 (默认: ./restored_code)")

	if len(sys.argv) == 1:
		parser.print_help()
		sys.exit(1)

	args = parser.parse_args()

	# 确保输出目录存在
	os.makedirs(args.output, exist_ok=True)

	restore_files(args.merged_file, args.output)
