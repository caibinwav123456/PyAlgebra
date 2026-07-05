from enum import auto
from .FlagsEnum import FlagsEnum

class TraitFlags(FlagsEnum):
	"""
	Mathematical trait bitmasks representing algebraic properties and capabilities of a domain.
	Enables runtime dispatch and verification based on algebraic structures like fields or Euclidean domains.
	"""
	# Indicates the domain supports Euclidean division (has a valuation function, quotient, and remainder)
	EUCLIDEAN = auto()
	# Indicates the domain supports exact division (every non-zero element has a multiplicative inverse)
	DIVISION = auto()
	# Indicates a multi-component structure, such as complex extensions or multi-variable polynomials
	COMPOSITE = auto()

# Verification logic
if __name__ == "__main__":
	print("Test values of TraitFlags...")
	# Explicitly outputing the raw bitmask integers for diagnostic clarity
	print(f"EUCLIDEAN: {TraitFlags.EUCLIDEAN.value}")
	print(f"DIVISION: {TraitFlags.DIVISION.value}")
	print(f"COMPOSITE: {TraitFlags.COMPOSITE.value}")
