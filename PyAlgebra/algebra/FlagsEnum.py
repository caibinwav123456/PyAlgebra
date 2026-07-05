from enum import IntEnum, auto

class FlagsEnum(IntEnum):
	"""
	An abstract IntEnum variant that generates binary power-of-two values.
	Designed to support efficient bitwise flag tracking (AND, OR, NOT) for algebraic state pipelines.
	"""
	def _generate_next_value_(name, start, count, last_values):
		"""
		Custom value generator invoked automatically by the Enum metaclass.
		Computes bitmasks sequentially by left-shifting the previous value.
		"""
		if not last_values:
			return 1
		return last_values[-1] << 1

# Verification logic
if __name__ == "__main__":
	class TestEnum(FlagsEnum):
		"""
		Temporary test enum to verify bitmask auto-generation logic.
		"""
		E1 = auto()  # Expected: 1  (1 << 0)
		E2 = auto()  # Expected: 2  (1 << 1)
		E3 = auto()  # Expected: 4  (1 << 2)
		E4 = auto()  # Expected: 8  (1 << 3)
		E5 = auto()  # Expected: 16 (1 << 4)
		E6 = auto()  # Expected: 32 (1 << 5)
	print("Test values of Enum Flags...")
	print(f"E1: {TestEnum.E1.value}")
	print(f"E2: {TestEnum.E2.value}")
	print(f"E3: {TestEnum.E3.value}")
	print(f"E4: {TestEnum.E4.value}")
	print(f"E5: {TestEnum.E5.value}")
	print(f"E6: {TestEnum.E6.value}")
