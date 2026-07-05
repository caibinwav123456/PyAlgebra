from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .AlgebraicWrapper import AlgebraicWrapper
from .DomainLevel import DomainLevel
from .TypeFactory import TypeFactory

class NilType(AlgebraicWrapper):
	"""
	The universal zero element annihilating all operational layers of the algebraic tower.
	Acts as a globally immutable, singleton representation of Level 0 (NIL).
	"""
	_instance = None
	_initialized = False

	def __init__(self):
		"""Guards instance initialization to preserve immutable state properties."""
		if NilType._initialized:
			return
		NilType._initialized=True
		super().__init__()
		# Forces structural anchoring to Level 0
		self.domain=DomainLevel.NIL

	def __new__(cls):
		"""Enforces the singleton design pattern to ensure system-wide uniqueness for Nil."""
		if cls._instance is None:
			cls._instance = super().__new__(cls)
		return cls._instance

	def __repr__(self):
		"""Returns the canonical string representation of the universal zero element."""
		return "0"

	def __add__(self, other):
		"""Evaluates the additive identity axiom: 0 + x = x over the algebraic domain."""
		return other

	def __sub__(self, other):
		"""Evaluates the subtraction axiom against the zero identity: 0 - x = -x."""
		return -other

	def __mul__(self, other):
		"""Evaluates the multiplicative annihilator axiom: 0 * x = 0 across all structural tiers."""
		return self

	def __neg__(self):
		"""The additive inverse of zero is structurally symmetric and maps to itself."""
		return self

	def __eq__(self, other) -> bool:
		"""Compares the current instance with another element by evaluating its semantic truthiness."""
		if self is other:
			return True
		return not other

	def __bool__(self):
		"""Marks this specific node as the global logical zero representation."""
		return False

	def normalize(self) -> None:
		"""Nil is structurally irreducible; asserts clean flag states and completes in-place."""
		verify(self.flags==0,AlgebraError.NORMALIZE_FLAG_NOT_ALIGNED,self)

	def promote(self, d : DomainLevel,cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""Acts as a defensive abstract signature stub; escalation rules are completely bypassed by Ring."""
		verify(self.flags==0,AlgebraError.FALLBACK_FLAG_NOT_ALIGNED,self)
		return self, cache

	def fallback(self,cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""Nil sits at the base of the tower and cannot undergo further domain demotions."""
		verify(self.flags==0,AlgebraError.FALLBACK_FLAG_NOT_ALIGNED,self)
		if cache is not None:
			cache.ok=True
		return self, cache

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.NIL, NilType)
