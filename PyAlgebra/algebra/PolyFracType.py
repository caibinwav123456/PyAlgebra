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

class PolyFracType(DivisionCompWrapper):
	"""
	Concrete representation of rational complex numbers / Gaussian rationals (Q(i)) at Level 3 (CPLX).
	Manages a quadratic field extension formed by orthogonal real and imaginary rational parts.
	"""
	def __init__(self, base_d : DomainLevel, num : CompRing, den : CompRing):
		super().__init__()
		# Anchors this concrete payload structurally to the Complex Domain level
		self.domain=DomainLevel.FRAC
		self.base_d=base_d
		verify(num.domain==self.base_d and den.domain==self.base_d,AlgebraError.DOMAIN_NOT_ALIGNED,num)
		verify(num.base_d==den.base_d,AlgebraError.DOMAIN_NOT_ALIGNED,den)
		verify(num.trait_flags==den.trait_flags,AlgebraError.TRAIT_NOT_ALIGNED,num,den)
		verify(num.trait_flags&(TraitFlags.EUCLIDEAN|TraitFlags.COMPOSITE),AlgebraError.TRAIT_NOT_ALIGNED,num)
		verify(den.trait_flags&(TraitFlags.EUCLIDEAN|TraitFlags.COMPOSITE),AlgebraError.TRAIT_NOT_ALIGNED,den)
		self.num=num
		self.den=den
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK | WrapperFlags.UNALIGNED_FOR_VARMAP)
		self.normalize() # this creates uniformed var_map for PolyFracType
		if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			VerifyAlgebraTree(self)

	def __iter__(self):
		class ItemTag:
			def __init__(self, power, tag):
				self.power=power
				self.tag=tag
		yield self.num, ItemTag(None, 1)
		yield self.den, ItemTag(None, 2)

	def normalize(self) -> None:
		"""
		Triggers an in-place canonical reduction cascading down to the nested rational sub-components.
		Clears the unnormalized state bitmask upon successful inner reduction.
		"""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED
			self.fake_create_var_map()

	def	fake_create_var_map(self):
		if self.flags & WrapperFlags.UNALIGNED_FOR_VARMAP:
			self.flags &= ~WrapperFlags.UNALIGNED_FOR_VARMAP
			self.var_map = None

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
		bases=cache.bases
		domain=bases.domain
		base_d=bases.base_d
		if domain == DomainLevel.POLY:
			from .RingUtils import wrap_up_with_container
			poly=wrap_up_with_container(node=self, d=base_d, base_d=bases.next.base_d if bases.next is not None else 0, bases=bases.next)
			newnode = TypeFactory.create(domain, base_d, [[poly,()]], bases.var_map)
			cache.ok=True
			return newnode, cache
		else:
			TRACE_LOG(WarningLevel.WARNING, \
				"""
				Attempting to escalate PolyFracType to PolyFracType, check upper bases,
				ensure this is not the top-level or the bottom-level but the middle-level base promotion.
				"""
			)
			# Enforces valid Division Ring contracts on the base complex shell before polynomial injection
			verify(domain == DomainLevel.FRAC, AlgebraError.BAD_PROMOTION, self, cache)
			verify(base_d == DomainLevel.POLY, AlgebraError.BAD_PROMOTION, self, cache)
			verify(bases.next is not None, AlgebraError.BAD_PROMOTION, self, cache)
			from .RingUtils import wrap_up_with_container
			one=TypeFactory.create(DomainLevel.INT,1)
			num=wrap_up_with_container(node=self, d=base_d, base_d=bases.next.base_d if bases.next is not None else 0, bases=bases.next)
			full_base_chain,_=CalcFullBaseChainOnRing(num)
			den=wrap_up_with_container(node=one, d=base_d, base_d=num.base_d, bases=full_base_chain.next)
			newnode = TypeFactory.create(domain, base_d, num, den)
			cache.ok = True
			return newnode, cache

	def fallback(self, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
		Bypasses allocations by returning the raw underlying real node directly.
		"""
		self.normalize()
		verify(cache is not None, AlgebraError.BAD_REDUCTION, self, cache)
		if self.den.bases is not None and self.den.wrappernode.domain==DomainLevel.INT and self.den.wrappernode.nval==1:
			verify(self.base_d==self.num.domain and self.base_d==self.den.domain, AlgebraError.BAD_REDUCTION, self, cache)
			cur_base=BaseList(self.domain, self.base_d, self.var_map, BaseList.get_copy(self.num.bases))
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
			return self.num.wrappernode, cache
		cache.ok=True
		if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			VerifyAlgebraTree(self, cache.bases)
		return self, cache

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.FRAC, PolyFracType)
