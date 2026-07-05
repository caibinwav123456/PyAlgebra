from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import EuclideanWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .TypeFactory import TypeFactory

class IntType(EuclideanWrapper):
	"""
	Concrete representation of rational integers (Z) at Level 1 (INT) of the algebraic tower.
	Wraps Python's arbitrary-precision integers as immutable algebraic elements.
	"""
	def __init__(self,n : int):
		super().__init__()
		# Anchors this concrete payload structurally to the Integer Domain level
		self.domain=DomainLevel.INT
		self.nval=n
		self.flags |= WrapperFlags.UNFALLBACK

	def __repr__(self) -> str:
		"""Returns the canonical decimal string representation of the rational integer."""
		return f"{self.nval}"

	def __add__(self, other: IntType) -> IntType:
		"""Implements standard rational integer addition over Z."""
		return IntType(self.nval+other.nval)

	def __sub__(self, other: IntType) -> IntType:
		"""Implements standard rational integer subtraction over Z."""
		return IntType(self.nval-other.nval)

	def __mul__(self, other: IntType) -> IntType:
		"""Implements standard rational integer multiplication over Z."""
		return IntType(self.nval*other.nval)

	def __neg__(self) -> IntType:
		"""Computes the exact additive inverse (-n) of the rational integer."""
		return IntType(-self.nval)

	def __eq__(self, other: IntType) -> bool:
		"""Verifies strict value equality between two rational integers."""
		return (self is other) or self.nval==other.nval

	def __divmod__(self, other: IntType) -> tuple[IntType, IntType]:
		"""
		The primary calculation engine for simultaneous quotient and remainder extraction over Z.
		Evaluates both targets in a single loop to minimize algebraic allocation overhead.
		"""
		# Zero-denominator check is bypassed here; safely intercepted by the outer RingEx container firewall.
		# verify(other.nval!=0,AlgebraError.DIVIDE_BY_ZERO,self,other)
		a, b=divmod(self.nval, other.nval)
		return IntType(a), IntType(b)

	def __bool__(self) -> bool:
		"""Evaluates to False if the element represents the logical integer zero additive identity."""
		return self.nval!=0

	def normalize(self) -> None:
		"""
		Performs an in-place canonical reduction of the element's internal structure.
		Integers are inherently canonical; clears the unnormalized tracking bitmask.
		"""
		self.flags &= ~WrapperFlags.UNNORMALIZED

	def promote(self, d : DomainLevel,cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational integer up the algebraic coercion tower.
		Delegates object generation to an external factory module to bypass circular loops.
		"""
		if d <= DomainLevel.INT:
			verify(cache is None, AlgebraError.BAD_PROMOTION, self, cache)
			return self, cache
		elif d <= DomainLevel.CPLX:
			verify(cache is None, AlgebraError.BAD_PROMOTION, self, cache)
			# Coerces smoothly to a baseline Rational node to delegate complex extension routing upstream
			return TypeFactory.create(DomainLevel.RAT,self.nval,1), cache
		else: # d >= DomainLevel.POLY:
			# Enforces valid Euclidean Domain contracts on the base coefficient shell before polynomial injection
			from .RingUtils import wrap_up_with_container
			coeff=wrap_up_with_container(self,DomainLevel.INT)
			node=TypeFactory.create(DomainLevel.POLY,DomainLevel.INT,[(coeff,[])],None)
			if cache is not None:
				node.flags |= WrapperFlags.RELAYED_WRAP
			return node, cache

	def fallback(self, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the integer down to the trivial zero ring if its mathematical valuation nullifies.
		Invokes the registry factory lookup to decouple compilation dependencies.
		"""
		if self.nval==0:
			return TypeFactory.create(DomainLevel.NIL), cache
		if cache is not None:
			cache.ok=True
		return self, cache

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.INT, IntType)
