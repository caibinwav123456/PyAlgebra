# =========================================================
# FILE: RingType.py
# =========================================================
from __future__ import annotations
from abc import ABC, abstractmethod

class div_struct:
	"""
	Blueprint descriptor encapsulating factory callbacks and reduction combinators
	for decomposing ring coefficients into fractional numerator/denominator pairs.
	Why: Decouples multivariate polynomial GCD content extraction from concrete coefficient types.
	"""
	def __init__(self, cb = None, cb_num_comb = None, cb_den_comb = None, ref_one_num = None, ref_one_den = None):
		self.cb_gen_ring = cb
		self.cb_num_comb = cb_num_comb
		self.cb_den_comb = cb_den_comb
		self.ref_one_num = ref_one_num
		self.ref_one_den = ref_one_den

class div_num_den:
	"""
	Container pairing the extracted integral numerator and denominator components
	of an algebraic element for content reduction.
	"""
	def __init__(self, num = None, den = None):
		self.num = num
		self.den = den

# --- Special Ring Element Interface ---
class CriticalElementIntf(ABC):
	"""
	Abstract interface defining identity element generators and predicates for algebraic structures.
	Why: Standardizes access to additive (0) and multiplicative (1) identities across 
	both raw kernels and polymorphic Ring shells without hardcoding concrete types.
	"""
	@abstractmethod
	def zero(self) -> RingType:
		"""
		Constructs and returns the canonical additive identity element (0) within the current algebraic domain.
		"""
		pass

	@abstractmethod
	def one(self) -> RingType:
		"""
		Constructs and returns the canonical multiplicative identity element (1) within the current algebraic domain.
		"""
		pass

	@abstractmethod
	def is_one(self) -> bool:
		"""
		Evaluates whether this element is strictly equal to the multiplicative identity (1) of its domain.
		"""
		pass

# --- Algebraic Reduction Interface ---
class ReductionIntf(ABC):
	"""
	Abstract interface exposing algebraic invertibility and fractional decomposition hooks.
	Why: Enables generic GCD, LCM, and primitive-part reduction algorithms to extract 
	common content factors uniformly across Z, Q, Q(i), R[x], and R(x).
	"""
	@abstractmethod
	def is_unit(self) -> bool:
		"""
		Evaluates whether this element is a multiplicative unit (possesses a multiplicative inverse within its ring).
		"""
		pass

	@abstractmethod
	def _get_div_struct_(self) -> div_struct:
		"""
		Retrieves the fractional decomposition blueprint for this ring type,
		providing constructor callbacks and GCD/LCM combinators for numerators and denominators.
		"""
		pass

	@abstractmethod
	def _get_num_den_(self) -> div_num_den:
		"""
		Decomposes this element into an integral numerator and denominator pair (`div_num_den`)
		for content extraction during polynomial reduction.
		"""
		pass

class RingType(CriticalElementIntf, ReductionIntf):
	"""
	The root mathematical interface establishing abstract ring axioms.
	Why: Mandates the strict structural contracts required for valid algebraic operations, 
	ensuring all derived kernels adhere to homomorphic evaluation rules.
	"""
	def __init__(self):
		super().__init__()

	# --- Fundamental Operators ---

	@abstractmethod
	def __add__(self, other : RingType) -> RingType:
		"""Executes exact ring addition, preserving topological alignment."""
		pass

	@abstractmethod
	def __sub__(self, other : RingType) -> RingType:
		"""Executes exact ring subtraction via the additive inverse."""
		pass

	@abstractmethod
	def __mul__(self, other : RingType) -> RingType:
		"""Executes exact ring multiplication across the algebraic domain."""
		pass

	@abstractmethod
	def __neg__(self) -> RingType:
		"""Computes the unique additive inverse element such that a + (-a) = 0."""
		pass

	@abstractmethod
	def __eq__(self, other: RingType) -> bool:
		"""
		Verifies strict mathematical equality between two ring elements.
		Why: Requires both operands to occupy the identical topological domain and 
		represent semantically identical values post-canonical reduction.
		"""
		pass

	def __bool__(self) -> bool:
		"""
		Evaluates the non-triviality of the element.
		Returns False strictly if the element is a verified mathematical zero or the Nil annihilator.
		"""
		return True

	# --- Special Ring Element ---

	def zero(self) -> RingType:
		"""Default fallback returning None to signal that the outer Ring shell should bind the universal Nil annihilator."""
		return None

	def one(self) -> RingType:
		"""Default fallback returning None to signal that the outer Ring shell should bind canonical integer unity (1)."""
		return None

	def is_one(self) -> bool:
		"""Default predicate returning False unless overridden by a domain-specific unity check."""
		return False

	# --- Algebraic Reduction Support ---

	def is_unit(self) -> bool:
		"""Default predicate returning False unless overridden by a domain-specific unit check."""
		return False

	def _get_div_struct_(self) -> div_struct:
		"""Default hook returning None for domains that do not support fractional content decomposition."""
		return None

	def _get_num_den_(self):
		"""Default hook returning None when no numerator/denominator decomposition is defined."""
		return None

class DivisionTrait(ABC):
	"""
	An independent root trait enabling precise algebraic field division (/).
	Why: Segregates field-specific axioms from general rings, guaranteeing that 
	components can safely undergo evaluation of multiplicative inverses.
	"""

	@abstractmethod
	def __truediv__(self, other: DivisionTrait) -> DivisionTrait:
		"""
		Executes exact field division.
		Contract: Must raise an AlgebraError if the denominator evaluates to a mathematical zero.
		"""
		pass

class EuclideanTrait(ABC):
	"""
	An independent root trait enabling algorithmic division with remainder.
	Why: Establishes the base contract for Euclidean domains (e.g., Integers, Polynomials), 
	providing default routing for floor division and modulo operations.
	"""

	@abstractmethod
	def __divmod__(self, other: EuclideanTrait) -> tuple[EuclideanTrait, EuclideanTrait]:
		"""
		The primary calculation engine for simultaneous quotient and remainder extraction.
		Why: Evaluates both targets in a single passive loop to minimize pipeline 
		allocation weight and prevent redundant AST traversals.
		"""
		pass

	def __floordiv__(self, other: EuclideanTrait) -> EuclideanTrait:
		"""Extracts the quotient by explicitly invoking the core __divmod__ contract."""
		quotient, _ = self.__divmod__(other)
		return quotient

	def __mod__(self, other: EuclideanTrait) -> EuclideanTrait:
		"""Extracts the remainder by explicitly invoking the core __divmod__ contract."""
		_, remainder = self.__divmod__(other)
		return remainder
