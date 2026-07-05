from __future__ import annotations
from abc import ABC, abstractmethod

class RingType(ABC):
	"""
	The root math interface establishing abstract ring axioms.
	Mandates the structural contracts required for valid algebraic operations.
	"""
	def __init__(self):
		super().__init__()

	# --- Fundamental Operators ---

	@abstractmethod
	def __add__(self, other : RingType) -> RingType:
		"""Performs exact ring addition."""
		pass

	@abstractmethod
	def __sub__(self, other : RingType) -> RingType:
		"""Performs exact ring subtraction via the additive inverse."""
		pass

	@abstractmethod
	def __mul__(self, other : RingType) -> RingType:
		"""Performs exact ring multiplication."""
		pass

	@abstractmethod
	def __neg__(self) -> RingType:
		"""Computes the unique additive inverse element such that a + (-a) = 0."""
		pass

	@abstractmethod
	def __eq__(self, other: RingType) -> bool:
		"""
		Verifies strict mathematical equality between two ring elements.
		Returns True if they occupy the same domain and represent identical values.
		"""
		pass

	def __bool__(self) -> bool:
		"""
		Evaluates if the element is non-trivial.
		Returns False only if the element is a verified zero or the trivial Nil element.
		"""
		return True

class DivisionTrait(ABC):
	"""
	An independent root trait enabling precise algebraic division (/).
	Guarantees that components can undergo evaluation of multiplicative inverses.
	"""

	@abstractmethod
	def __truediv__(self, other: DivisionTrait) -> DivisionTrait:
		"""
		Executes exact division.
		Must raise ZeroDivisionError if the denominator evaluates to a mathematical zero.
		"""
		pass

class EuclideanTrait(ABC):
	"""
	An independent root trait enabling algorithmic division with remainder.
	Provides base default methods for standard floor division and modulo redirection.
	"""

	@abstractmethod
	def __divmod__(self, other: EuclideanTrait) -> tuple[EuclideanTrait, EuclideanTrait]:
		"""
		The primary calculation engine for simultaneous quotient and remainder extraction.
		Must evaluate both targets in a single passive loop to minimize pipeline allocation weight.
		"""
		pass

	def __floordiv__(self, other: EuclideanTrait) -> EuclideanTrait:
		"""Extracts and returns the quotient by explicitly invoking the core __divmod__ contract."""
		quotient, _ = self.__divmod__(other)
		return quotient

	def __mod__(self, other: EuclideanTrait) -> EuclideanTrait:
		"""Extracts and returns the remainder by explicitly invoking the core __divmod__ contract."""
		_, remainder = self.__divmod__(other)
		return remainder
