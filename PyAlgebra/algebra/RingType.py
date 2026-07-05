# =========================================================
# FILE: RingType.py
# =========================================================
from __future__ import annotations
from abc import ABC, abstractmethod

class RingType(ABC):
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
