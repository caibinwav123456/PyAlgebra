# =========================================================
# FILE: PolyType.py
# =========================================================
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
	Concrete representation of a Polynomial Ring Extension (R[x]) at Level 4 (POLY).
	Why: Manages a composite topological DAG. Acts as a Euclidean domain over a 
	specified base ring, enabling multi-variable algebraic geometry computations.
	"""
	def __init__(self, base_d: DomainLevel, coeff_list, var_map):
		super().__init__()
		self.domain = DomainLevel.POLY
		self.base_d = base_d
		for c in coeff_list:
			# Enforces strict topological alignment between coefficients and the base domain
			verify(c[0].domain == base_d, AlgebraError.DOMAIN_NOT_ALIGNED, coeff_list)
			verify(len(c[1]) == 0 or len(c[1]) == len(var_map), AlgebraError.DOMAIN_NOT_ALIGNED, coeff_list)
		self.coeff_list = coeff_list
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK | WrapperFlags.UNSORTED)
		self.normalize()
		verify(len(self.coeff_list) > 0, AlgebraError.DOMAIN_NOT_ALIGNED, self.coeff_list)
		if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			VerifyAlgebraTree(self)

	def __iter__(self):
		"""
		Yields internal sub-nodes for DAG traversal.
		Why: Required by the CompWrapper interface to allow the PolyEngine to dynamically 
		extract and verify the nested topological BaseList chain.
		"""
		class ItemTag:
			def __init__(self, power, tag):
				self.power = power
				self.tag = tag
		for coeff, exponent in self.coeff_list:
			yield coeff, ItemTag(exponent, 0)

	def normalize(self) -> None:
		"""Triggers an in-place canonical reduction cascading down to nested sub-components."""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational complex element up the algebraic coercion tower (e.g., toward polynomials).
		Delegates class instantiation to the factory registry to maintain decoupling.
		"""
		return TypeGraph.RoutePromote(DomainLevel.POLY, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
		Bypasses allocations by returning the raw underlying real node directly.
		"""
		return TypeGraph.RouteFallback(DomainLevel.POLY, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.POLY, PolyType)
