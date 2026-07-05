from enum import IntEnum, auto

class AlgebraError(IntEnum):
	"""Error codes mapping directly to specific failures in the promotion and verification pipelines."""
	NO_ERROR = 0
	# Triggered when algebraic flags do not align during an element fallback operation
	FALLBACK_FLAG_NOT_ALIGNED = auto()
	# Triggered when normalization constraints are breached or mismatched across elements
	NORMALIZE_FLAG_NOT_ALIGNED = auto()
	# Triggered when a binary operation is attempted on elements from incompatible domains
	DOMAIN_NOT_ALIGNED = auto()
	# Triggered when a hard boundary breach occurs between uncoercible structural domains
	DOMAIN_CONFLICT = auto()
	# Triggered when operands violate characteristic or capability constraints (e.g., Euclidean vs Division)
	TRAIT_NOT_ALIGNED = auto()
	# Triggered when a division operation attempts to use an algebraic or literal zero denominator
	DIVIDE_BY_ZERO = auto()
	# Triggered when a canonical reduction fails or produces inconsistent verification states
	BAD_REDUCTION = auto()

# Verification logic
if __name__ == "__main__":
	print("Test values of AlgebraError...")
	print(AlgebraError.NO_ERROR.value)
	print(AlgebraError.FALLBACK_FLAG_NOT_ALIGNED.value)
	print(AlgebraError.NORMALIZE_FLAG_NOT_ALIGNED.value)
	print(AlgebraError.DOMAIN_NOT_ALIGNED.value)
	print(AlgebraError.DOMAIN_CONFLICT.value)
	print(AlgebraError.TRAIT_NOT_ALIGNED.value)
	print(AlgebraError.DIVIDE_BY_ZERO.value)
	print(AlgebraError.BAD_REDUCTION.value)
