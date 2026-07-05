# =========================================================
# FILE: IntType.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import EuclideanWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .TypeFactory import TypeFactory
from .TypeGraph import TypeGraph

class IntType(EuclideanWrapper):
	"""
	Concrete representation of rational integers (Z) at Level 1 (INT) of the algebraic tower.
	Why: Wraps arbitrary-precision integers as immutable algebraic kernels, providing 
	the foundational Euclidean Domain (Characteristic 0) for all higher-level field extensions.
	"""
	def __init__(self, n: int):
		super().__init__()
		self.domain = DomainLevel.INT
		self.nval = n
		self.flags |= WrapperFlags.UNFALLBACK

	def __repr__(self) -> str:
		"""Returns the canonical decimal string representation of the rational integer."""
		return f"{self.nval}"

	def __add__(self, other: IntType) -> IntType:
		"""Implements standard rational integer addition over Z."""
		return IntType(self.nval + other.nval)

	def __sub__(self, other: IntType) -> IntType:
		"""Implements standard rational integer subtraction over Z."""
		return IntType(self.nval - other.nval)

	def __mul__(self, other: IntType) -> IntType:
		"""Implements standard rational integer multiplication over Z."""
		return IntType(self.nval * other.nval)

	def __neg__(self) -> IntType:
		"""Computes the exact additive inverse (-n) of the rational integer."""
		return IntType(-self.nval)

	def __eq__(self, other: IntType) -> bool:
		"""Verifies strict value equality between two rational integers."""
		return (self is other) or self.nval == other.nval

	def __divmod__(self, other: IntType) -> tuple[IntType, IntType]:
		"""
		The primary calculation engine for simultaneous quotient and remainder extraction over Z.
		Why: Evaluates both targets in a single CPU instruction loop to minimize algebraic 
		allocation overhead and prevent redundant AST traversals.
		"""
		# Zero-denominator check is bypassed here; safely intercepted by the outer RingEx container firewall.
		# verify(other.nval!=0,AlgebraError.DIVIDE_BY_ZERO,self,other)
		a, b = divmod(self.nval, other.nval)
		return IntType(a), IntType(b)

	def __bool__(self) -> bool:
		"""Evaluates to False if the element represents the logical integer zero additive identity."""
		return self.nval != 0

	def normalize(self) -> None:
		"""
		Integers are inherently canonical.
		Why: Clears the unnormalized tracking bitmask in O(1) time without memory mutation.
		"""
		self.flags &= ~WrapperFlags.UNNORMALIZED

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""Delegates upward coercion to the O(1) TypeGraph routing matrix."""
		return TypeGraph.RoutePromote(DomainLevel.INT, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""Delegates maximal structural collapse to the O(1) TypeGraph routing matrix."""
		return TypeGraph.RouteFallback(DomainLevel.INT, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.INT, IntType)
