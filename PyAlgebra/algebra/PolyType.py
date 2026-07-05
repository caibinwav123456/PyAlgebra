from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, DebugLevel, DEBUG_LEVEL
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import EuclideanCompWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .TraitFlags import TraitFlags
from .BaseList import BaseList
from .PolyEngine import *
from .TypeFactory import TypeFactory
from .TypeGraph import TypeGraph

class PolyType(EuclideanCompWrapper):
	"""
	Concrete representation of rational complex numbers / Gaussian rationals (Q(i)) at Level 3 (CPLX).
	Manages a quadratic field extension formed by orthogonal real and imaginary rational parts.
	"""
	def __init__(self, base_d : DomainLevel, coeff_list, var_map):
		super().__init__()
		# Anchors this concrete payload structurally to the Complex Domain level
		self.domain=DomainLevel.POLY
		self.base_d=base_d
		verify(len(coeff_list) > 0, AlgebraError.DOMAIN_NOT_ALIGNED, coeff_list)
		for c in coeff_list:
			verify(c[0].domain==base_d,AlgebraError.DOMAIN_NOT_ALIGNED,coeff_list)
			verify(len(c[1]) == 0 or len(c[1]) == len(var_map), AlgebraError.DOMAIN_NOT_ALIGNED, coeff_list)
		self.coeff_list=coeff_list
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK | WrapperFlags.UNSORTED)
		self.normalize()
		if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			VerifyAlgebraTree(self)

	def __iter__(self):
		class ItemTag:
			def __init__(self, power, tag):
				self.power=power
				self.tag=tag
		for coeff, exponent in self.coeff_list:
			yield coeff, ItemTag(exponent, 0)

	def normalize(self) -> None:
		"""
		Triggers an in-place canonical reduction cascading down to the nested rational sub-components.
		Clears the unnormalized state bitmask upon successful inner reduction.
		"""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED

	def promote(self, d : DomainLevel, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational complex element up the algebraic coercion tower (e.g., toward polynomials).
		Delegates class instantiation to the factory registry to maintain decoupling.
		"""
		return TypeGraph.RoutePromote(DomainLevel.POLY, d, self, cache)

	def fallback(self, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
		Bypasses allocations by returning the raw underlying real node directly.
		"""
		return TypeGraph.RouteFallback(DomainLevel.POLY, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.POLY, PolyType)
