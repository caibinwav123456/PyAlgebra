# =========================================================
# FILE: TraitFlags.py
# =========================================================
from enum import auto
from .FlagsEnum import FlagsEnum

class TraitFlags(FlagsEnum):
	"""
	Orthogonal mathematical trait bitmasks representing algebraic capabilities of a domain.
	Why: Enables O(1) runtime dispatch and contract verification based on abstract 
	algebraic structures (e.g., Fields vs. Euclidean domains) without RTTI overhead.
	"""
	# Indicates the domain supports Euclidean division (possesses a valuation function, quotient, and remainder)
	EUCLIDEAN = auto()
	# Indicates the domain supports exact division (every non-zero element possesses a multiplicative inverse)
	DIVISION = auto()
	# Indicates a multi-component topological structure (e.g., complex extensions or multi-variable polynomials)
	COMPOSITE = auto()

# Verification logic
if __name__ == "__main__":
	print("Test values of TraitFlags...")
	print(f"EUCLIDEAN: {TraitFlags.EUCLIDEAN.value}")
	print(f"DIVISION: {TraitFlags.DIVISION.value}")
	print(f"COMPOSITE: {TraitFlags.COMPOSITE.value}")
