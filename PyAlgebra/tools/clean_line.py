import re
import os

def sanitize_phantom_lines_cross_platform(file_path: str) -> bool:
	"""
	Scans and sanitizes a source file by neutralizing phantom lines 
	across heterogeneous OS environments (Windows CRLF, POSIX LF, Legacy CR).
	
	Why: By explicitly freezing the Universal Newlines translation layer (newline=''), 
	we guarantee bit-perfect preservation of the original file's newline signature, 
	preventing Git hash invalidation and unintended cross-platform mutations.
	"""
	# Pre-compile the DFA state machine for exact payload matching
	pattern = re.compile(r"^[ \t]+$")
	temp_path = f"{file_path}.tmp"
	lineno=0
	modified=False
	try:
		# newline='' disables implicit line-ending translation.
		# This acts as a transparent byte-passthrough for CRLF / LF.
		with open(file_path, 'r', encoding='utf-8', newline='') as src_file, \
			 open(temp_path, 'w', encoding='utf-8', newline='') as dst_file:

			for line in src_file:
				# Strip trailing Carriage Returns and Line Feeds to expose the raw payload
				core_payload = line.rstrip('\r\n')
				lineno+=1

				# Execute O(1) state evaluation on the stripped node
				if pattern.match(core_payload):
					# Slicing the original line guarantees we capture the EXACT 
					# line ending sequence (\r\n, \n, or \r) without OS bias.
					original_ending = line[len(core_payload):]

					# Collapse the phantom whitespace but inject the native newline
					dst_file.write(original_ending)
					print(f"line: {lineno} modified")
					modified=True
				else:
					# Pass through structurally valid nodes perfectly intact
					dst_file.write(line)

		# Atomic file replacement (POSIX compliant, lock-free swap on modern FS)
		if modified:
			os.replace(temp_path, file_path)
		else:
			os.remove(temp_path)

	except OSError as e:
		# Hard fail-safe: Rollback the allocation footprint upon interruption
		if os.path.exists(temp_path):
			os.remove(temp_path)
		raise RuntimeError(f"File IO operation failed: {e}")
	return modified

def walk_files(source_dir):
	"""
	将指定目录下的所有 Python 源码连缀成一个大文本文件，
	并在每个文件开头标记相对路径，方便 AI 建立全局上下文索引。
	"""

	file_count = 0

	# 递归遍历目录
	for root, _, files in os.walk(source_dir):
		for file in files:
			if file.endswith(".py"):
				# 排除本脚本自身
				if file == os.path.basename(__file__):
					continue

				full_path = os.path.join(root, file)
				rel_path = os.path.relpath(full_path, source_dir)

				if os.path.exists(full_path):
					if sanitize_phantom_lines_cross_platform(full_path):
						print(f"已修改文件: {rel_path}")
						file_count += 1

	print(f"\n全部修改完成！共修改 {file_count} 个核心源码模块。")

if __name__ == "__main__":
	# 您的 CAS 核心库根目录（例如包含 Poly、Algebra 的总文件夹）
	MY_CAS_DIR = r"./algebra" 

	walk_files(MY_CAS_DIR)
