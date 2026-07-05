# =========================================================
# FILE: PolyFracType.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, WarningLevel, TRACE_LOG
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import DivisionCompWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .TraitFlags import TraitFlags
from .BaseList import BaseList
from .PolyEngine import *
from .TypeFactory import TypeFactory
from .TypeGraph import TypeGraph

class PolyFracType(DivisionCompWrapper):
	"""
	Concrete representation of a Field of Rational Functions (R(x)) at Level 5 (FRAC).
	Why: Manages a division ring over a composite topology. Enforces strict structural 
	isomorphism between the numerator and denominator DAGs.
	"""
	def __init__(self, base_d: DomainLevel, num: CompRing, den: CompRing):
		super().__init__()
		self.domain = DomainLevel.FRAC
		self.base_d = base_d
		# Enforces strict topological isomorphism across the rational function components
		verify(num.domain == self.base_d and den.domain == self.base_d, AlgebraError.DOMAIN_NOT_ALIGNED, num)
		verify(num.base_d == den.base_d, AlgebraError.DOMAIN_NOT_ALIGNED, den)
		verify(num.trait_flags == den.trait_flags, AlgebraError.TRAIT_NOT_ALIGNED, num, den)
		verify(num.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.COMPOSITE), AlgebraError.TRAIT_NOT_ALIGNED, num)
		verify(den.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.COMPOSITE), AlgebraError.TRAIT_NOT_ALIGNED, den)
		self.num = num
		self.den = den
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK | WrapperFlags.UNALIGNED_FOR_VARMAP)
		self.normalize() # this creates uniformed var_map for PolyFracType
		if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			VerifyAlgebraTree(self)

	def __iter__(self):
		"""Yields internal numerator and denominator sub-nodes for DAG traversal."""
		class ItemTag:
			def __init__(self, power, tag):
				self.power = power
				self.tag = tag
		yield self.num, ItemTag(None, 1)
		yield self.den, ItemTag(None, 2)

	def normalize(self) -> None:
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED
			self.fake_create_var_map()

	def fake_create_var_map(self):
		"""Aligns the variable mapping topology between numerator and denominator."""
		if self.flags & WrapperFlags.UNALIGNED_FOR_VARMAP:
			self.flags &= ~WrapperFlags.UNALIGNED_FOR_VARMAP
			self.var_map = None

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational complex element up the algebraic coercion tower (e.g., toward polynomials).
		Delegates class instantiation to the factory registry to maintain decoupling.
		"""
		return TypeGraph.RoutePromote(DomainLevel.FRAC, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
		Bypasses allocations by returning the raw underlying real node directly.
		"""
		return TypeGraph.RouteFallback(DomainLevel.FRAC, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.FRAC, PolyFracType)
