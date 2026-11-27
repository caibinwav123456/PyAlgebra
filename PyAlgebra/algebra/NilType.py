# =========================================================
# FILE: NilType.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .AlgebraicWrapper import AlgebraicWrapper
from .DomainLevel import DomainLevel
from .TypeFactory import TypeFactory

class NilType(AlgebraicWrapper):
	"""
	The universal zero element (annihilator) representing the Trivial Ring.
	Why: Implements the Singleton pattern to ensure system-wide uniqueness. This allows 
	the CAS engine to perform ultra-fast O(1) identity checks (`is` operator) instead of 
	deep value comparisons when evaluating mathematical zeros across the DAG.
	"""
	_instance = None
	_initialized = False

	def __init__(self):
		"""Guards instance initialization to preserve strict immutable state properties."""
		if NilType._initialized:
			return
		NilType._initialized = True
		super().__init__()
		self.domain = DomainLevel.NIL

	def __new__(cls):
		"""Enforces the Singleton memory layout to guarantee pointer-level equality."""
		if cls._instance is None:
			cls._instance = super().__new__(cls)
		return cls._instance

	def __repr__(self):
		"""Returns the canonical string representation of the universal zero element."""
		return "0"

	def __add__(self, other):
		"""Evaluates the additive identity axiom: 0 + x = x over any algebraic domain."""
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
		"""
		Evaluates semantic truthiness.
		Why: Any element that mathematically reduces to zero is considered equal to Nil.
		"""
		if self is other:
			return True
		return not other

	def __bool__(self):
		"""Marks this specific node as the global logical zero representation."""
		return False

	def normalize(self) -> None:
		"""Nil is structurally irreducible; asserts clean flag states in O(1) time."""
		verify(self.flags == 0, AlgebraError.NORMALIZE_FLAG_NOT_ALIGNED, self)

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""Acts as a topological sink; escalation rules are completely bypassed by the outer Ring."""
		verify(self.flags == 0, AlgebraError.FALLBACK_FLAG_NOT_ALIGNED, self)
		from .TypeGraph import TypeGraph
		return TypeGraph.RoutePromote(DomainLevel.NIL, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""Nil sits at the absolute base of the coercion tower and cannot undergo further demotion."""
		verify(self.flags == 0, AlgebraError.FALLBACK_FLAG_NOT_ALIGNED, self)
		if cache is not None:
			cache.ok = True
		return self, cache

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.NIL, NilType)
