import os
SRC_FILES=[
"__init__.py",
"AlgebraError.py",
"Utility.py",
"FlagsEnum.py",
"WrapperFlags.py",
"TraitFlags.py",
"DomainLevel.py",
"BaseList.py",
"SpecialCache.py",
"CommStruct.py",
"RingType.py",
"AlgebraicWrapper.py",
"WrapperEx.py",
"Ring.py",
"RingEx.py",
"RingUtils.py",
"MCD.py",
"NilType.py",
"IntType.py",
"GaussianInt.py",
"RatType.py",
"RatCplxType.py",
"PolyEngine.py",
"PolyType.py",
"PolyFracType.py",
"PolyMath.py",
"Reduction.py",
"TypeFactory.py",
"TypeGraph.py"]
normal=False
#normal=True
def stitch_cas_code(source_dir, output_file_path):
	global normal
	"""
	将指定目录下的所有 Python 源码连缀成一个大文本文件，
	并在每个文件开头标记相对路径，方便 AI 建立全局上下文索引。
	"""
	# 确保输出目录存在
	output_dir = os.path.dirname(output_file_path)
	if output_dir and not os.path.exists(output_dir):
		os.makedirs(output_dir)

	with open(output_file_path, "w", encoding="utf-8") as outfile:
		# 写入全局战略引导头部
		outfile.write("# =========================================================\n")
		outfile.write("# CAS KERNEL SOURCE CODE CODEBASE ASSEMBLY\n")
		outfile.write("# =========================================================\n\n")

		file_count = 0

		# 递归遍历目录
		for root, _, files in os.walk(source_dir):
			flist=files if normal else SRC_FILES
			for file in flist:
				if file.endswith(".py"):
					# 排除本脚本自身
					if file == os.path.basename(__file__):
						continue

					full_path = os.path.join(root, file)
					rel_path = os.path.relpath(full_path, source_dir)

					# 写入清晰的文件边界定义标签
					outfile.write(f"FILE: {rel_path}\n")
					outfile.write(f"```\n")

					try:
						with open(full_path, "r", encoding="utf-8") as infile:
							outfile.write(infile.read())
						file_count += 1
						print(f"已成功连缀模块: {rel_path}")
					except Exception as e:
						print(f"读取文件失败 {rel_path}: {str(e)}")

					outfile.write(f"```\n")

		print(f"\n[战报] 连缀合拢完成！共打包 {file_count} 个核心源码模块。")
		print(f"[输出] 全量大部队资产已集中在: {output_file_path}")

if __name__ == "__main__":
	# -------------------------------------------------------------
	# 统帅请在此配置您的本地路径
	# -------------------------------------------------------------
	# 您的 CAS 核心库根目录（例如包含 Poly、Algebra 的总文件夹）
	MY_CAS_DIR = r"./algebra" 

	# 连缀后的全量大文本输出路径
	OUTPUT_TEXT_FILE = r"./cas_all_in_one.txt"

	# 执行大兵团合拢
	stitch_cas_code(MY_CAS_DIR, OUTPUT_TEXT_FILE)
