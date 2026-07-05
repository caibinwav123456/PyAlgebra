from enum import auto
from .FlagsEnum import FlagsEnum

class WrapperFlags(FlagsEnum):
	"""
	State bitmasks indicating processing requirements for an AlgebraicWrapper element.
	Acts as a bitwise checklist for evaluation algorithms before operations are performed.
	"""
	# Indicates that the algebraic element is in a raw state and needs reduction/simplification
	UNNORMALIZED = auto()
	# Indicates that the element has not been optimized for demotion to a simpler mathematical domain
	UNFALLBACK = auto()
	# Indicates the terms within a composite structure (e.g., polynomial) lack canonical ordering
	UNSORTED = auto()
	# Indicates the variable mapping topology is out of sync with the underlying coefficients
	UNALIGNED_FOR_VARMAP = auto()
	# Indicates a proxy wrapper used to safely trampoline base types into composite promotion pipelines
	RELAYED_WRAP = auto()

# Verification logic
if __name__ == "__main__":
	print("Test values of WrapperFlags...")
	# Explicitly outputing the raw bitmask integers for diagnostic clarity
	print(f"UNNORMALIZED: {WrapperFlags.UNNORMALIZED.value}")
	print(f"UNFALLBACK: {WrapperFlags.UNFALLBACK.value}")
	print(f"UNSORTED: {WrapperFlags.UNSORTED.value}")
	print(f"UNALIGNED_FOR_VARMAP: {WrapperFlags.UNALIGNED_FOR_VARMAP.value}")
	print(f"RELAYED_WRAP: {WrapperFlags.RELAYED_WRAP.value}")
