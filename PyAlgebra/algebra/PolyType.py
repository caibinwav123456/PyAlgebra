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
		verify(cache is not None, AlgebraError.BAD_PROMOTION, self, cache)
		if cache.bases is None:
			cache.ok=True
			return self, cache
		verify(cache.bases.domain==d, AlgebraError.BAD_PROMOTION, self, cache)
		if self.flags & WrapperFlags.RELAYED_WRAP:
			node=self.coeff_list[0][0].wrappernode
		else:
			node=self
		bases=cache.bases
		domain=bases.domain
		base_d=bases.base_d
		if domain == DomainLevel.POLY:
			from .RingUtils import wrap_up_with_container
			poly=wrap_up_with_container(node=node, d=base_d, base_d=bases.next.base_d if bases.next is not None else 0, bases=bases.next)
			newnode = PolyType(base_d,[[poly,()]],bases.var_map)
			cache.ok=True
			return newnode, cache
		else: #d == DomainLevel.FRAC
			# Enforces valid Division Ring contracts on the base complex shell before polynomial injection
			verify(domain==DomainLevel.FRAC, AlgebraError.BAD_PROMOTION, self, cache)
			from .RingUtils import wrap_up_with_container
			one=TypeFactory.create(DomainLevel.INT,1)
			num=wrap_up_with_container(node=node, d=base_d, base_d=bases.next.base_d if bases.next is not None else 0, bases=bases.next)
			full_base_chain,_=CalcFullBaseChainOnRing(num)
			den=wrap_up_with_container(node=one, d=base_d, base_d=num.base_d, bases=full_base_chain.next)
			newnode = TypeFactory.create(domain, base_d, num, den)
			cache.ok=True
			return newnode, cache

	def fallback(self, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
		Bypasses allocations by returning the raw underlying real node directly.
		"""
		self.normalize()
		verify(cache is not None, AlgebraError.BAD_REDUCTION, self, cache)
		if len(self.coeff_list)==1 and not self.coeff_list[0][1]:
			item=self.coeff_list[0][0]
			verify(self.base_d==item.domain, AlgebraError.BAD_REDUCTION, self, cache)
			cur_base=BaseList(self.domain, self.base_d, self.var_map, BaseList.get_copy(item.bases) if item.trait_flags & TraitFlags.COMPOSITE else None)
			"""
			NOTE: Here we can modify the next attribute of BaseList to add to tail safely
			since this list is maintained sololy by the _dispatch_fallback_ method without any sharing
			"""
			if cache.bases is None:
				cache.bases=cur_base
				cache.last=cur_base
			else:
				cache.last.next=cur_base
				cache.last=cur_base
			# Trust the inner layer to have been already completely fallen back in previous algebraic computations to save time.
			cache.ok=True
			if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
				VerifyAlgebraTree(self, cur_base)
			return item.wrappernode, cache
		cache.ok=True
		if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			VerifyAlgebraTree(self, cache.bases)
		return self, cache

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.POLY, PolyType)
