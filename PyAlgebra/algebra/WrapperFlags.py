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

# Verification logic
if __name__ == "__main__":
	print("Test values of WrapperFlags...")
	# Explicitly outputing the raw bitmask integers for diagnostic clarity
	print(f"UNNORMALIZED: {WrapperFlags.UNNORMALIZED.value}")
	print(f"UNFALLBACK: {WrapperFlags.UNFALLBACK.value}")
