# =========================================================
# FILE: WrapperFlags.py
# =========================================================
from enum import auto
from .FlagsEnum import FlagsEnum

class WrapperFlags(FlagsEnum):
	"""
	Orthogonal state bitmasks indicating the processing lifecycle of an AlgebraicWrapper.
	Why: Acts as a bitwise finite state machine (FSM) checklist, allowing evaluation 
	algorithms to short-circuit redundant normalizations or coercions in O(1) time.
	"""
	# Indicates the algebraic element is in a raw state and requires canonical reduction
	UNNORMALIZED = auto()
	# Indicates the element has not yet been evaluated for maximal structural collapse (demotion)
	UNFALLBACK = auto()
	# Indicates the terms within a composite structure (e.g., polynomial) lack canonical ordering
	UNSORTED = auto()
	# Indicates the variable mapping topology is out of sync with the underlying coefficients
	UNALIGNED_FOR_VARMAP = auto()

# Verification logic
if __name__ == "__main__":
	print("Test values of WrapperFlags...")
	print(f"UNNORMALIZED: {WrapperFlags.UNNORMALIZED.value}")
	print(f"UNFALLBACK: {WrapperFlags.UNFALLBACK.value}")
	print(f"UNSORTED: {WrapperFlags.UNSORTED.value}")
	print(f"UNALIGNED_FOR_VARMAP: {WrapperFlags.UNALIGNED_FOR_VARMAP.value}")
