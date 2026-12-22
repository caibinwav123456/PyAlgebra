# =========================================================
# FILE: RingEx.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, RuntimeConfig, DebugLevel
from .RingType import EuclideanTrait, DivisionTrait
from .Ring import Ring, RingCheckFlags
from .DomainLevel import DomainLevel, get_trait_with_domain
from .AlgebraicWrapper import AlgebraicWrapper
from .TraitFlags import TraitFlags
from .NilType import NilType
from .SpecialCache import special_cache, SpecialCacheStatus
from .BaseList import BaseList
import copy

class EuclideanRing(Ring, EuclideanTrait):
	"""
	A specialized algebraic shell enforcing Euclidean domain behaviors.
	Why: Guarantees the existence of a well-defined division-with-remainder mechanism 
	via a valuation function, rejecting incompatible operands at the type level.
	"""
	def __init__(self, node: AlgebraicWrapper, d: DomainLevel, **kargs):
		super().__init__(node=node, d=d, **kargs)
		self.trait_flags |= TraitFlags.EUCLIDEAN

	def __divmod__(self, other: EuclideanRing) -> tuple[EuclideanRing, EuclideanRing]:
		"""
		The primary calculation engine for simultaneous quotient and remainder extraction.
		Why: Evaluates both targets in a single operation to minimize pipeline allocation 
		overhead and prevent redundant AST traversals.
		"""
		# Explicitly requests trait promotion to align operands within a valid Euclidean domain
		verify(bool(other), AlgebraError.DIVIDE_BY_ZERO, self, other)
		if self is other:
			verify(self._specified_check_(self), AlgebraError.TRAIT_NOT_ALIGNED, self)
			if not (self.trait_flags & TraitFlags.COMPOSITE):
				verify(self.wrappernode.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self)
			return self.one(), self.zero()
		r1_pro, r2_pro, cache, subst_oper = Ring._check_and_promote_(self, other, RingCheckFlags.PROMOTE_WITH_TRAIT)
		if not r1_pro:
			return self, self
		elif other.is_one():
			return self, self.zero()
		quotient, reminder = r1_pro.__divmod__(r2_pro) if subst_oper is None else subst_oper(r1_pro, r2_pro)
		quotient, qcache = AlgebraicWrapper._dispatch_fallback_(quotient, self._init_cache_())
		reminder, rcache = AlgebraicWrapper._dispatch_fallback_(reminder, self._init_cache_())
		if cache is not None:
			cache2 = copy.copy(cache)
			cache.link(qcache)
			cache2.link(rcache)
		else:
			cache2 = None
			verify(quotient.domain <= self.domain and reminder.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self, other)
		return self._gen_ring_(quotient, self.domain, cache), self._gen_ring_(reminder, self.domain, cache2)

	def _specified_check_(self, other: EuclideanRing) -> bool:
		"""Polymorphicly overrides the base contract to enforce operational constraints on Euclidean elements."""
		if not super()._specified_check_(other):
			return False
		return bool(self.trait_flags & TraitFlags.EUCLIDEAN)

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, cache: special_cache = None) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve Euclidean trait constraints."""
		return EuclideanRing(node, d)

class DivisionRing(Ring, DivisionTrait):
	"""
	A specialized algebraic shell enforcing field-wise division traits.
	Why: Provides the core container logic for algebraic field extensions (e.g., Rationals), 
	ensuring every non-zero element possesses a multiplicative inverse.
	"""
	def __init__(self, node: AlgebraicWrapper, d: DomainLevel, **kargs):
		super().__init__(node=node, d=d, **kargs)
		self.trait_flags |= TraitFlags.DIVISION

	def __truediv__(self, other: DivisionRing) -> DivisionRing:
		"""
		Executes exact field-wise division by multiplying with the inverse of the denominator.
		Why: Explicitly requests trait promotion to align operands within a valid division 
		ring or field before executing the kernel operation.
		"""
		# Explicitly requests trait promotion to align operands within a valid division ring or field
		verify(bool(other), AlgebraError.DIVIDE_BY_ZERO, self, other)
		if self is other:
			verify(self._specified_check_(self), AlgebraError.TRAIT_NOT_ALIGNED, self)
			if not (self.trait_flags & TraitFlags.COMPOSITE):
				verify(self.wrappernode.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self)
			return self.one()
		r1_pro, r2_pro, cache, subst_oper = Ring._check_and_promote_(self, other, RingCheckFlags.PROMOTE_WITH_TRAIT)
		if not r1_pro or other.is_one():
			return self
		res = (r1_pro / r2_pro) if subst_oper is None else subst_oper(r1_pro, r2_pro)
		res, rescache = AlgebraicWrapper._dispatch_fallback_(res, self._init_cache_())
		if cache is not None:
			cache.link(rescache)
		else:
			verify(res.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self, other)
		return self._gen_ring_(res, self.domain, cache)

	def _specified_check_(self, other: DivisionRing) -> bool:
		"""Polymorphicly overrides the base contract to enforce operational constraints on division ring elements."""
		if not super()._specified_check_(other):
			return False
		return bool(self.trait_flags & TraitFlags.DIVISION)

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, cache: special_cache = None) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve division ring trait constraints."""
		return DivisionRing(node, d)

class CompRing(Ring):
	"""
	A specialized algebraic shell tracking elements that exhibit a composite structural topology.
	Why: Maintains multi-variable and multi-component algebraic boundaries (BaseList) 
	down the coercion tower, ensuring topological integrity during deep AST evaluation.
	"""
	def __init__(self, node: AlgebraicWrapper, d: DomainLevel, base_d: DomainLevel = DomainLevel.NIL, bases=None, **kargs):
		super().__init__(node=node, d=d, **kargs)
		self.trait_flags |= TraitFlags.COMPOSITE
		self.base_d = base_d
		self.bases = bases

	def __repr__(self) -> str:
		return f"({self.wrappernode!r}, bases = {self.bases!r})"

	def __iter__(self):
		return self.promote_to_top_level().__iter__()

	def _specified_check_(self, other: CompRing) -> bool:
		"""Polymorphicly overrides the base contract to enforce operational constraints on composite elements."""
		if not super()._specified_check_(other):
			return False
		return bool(self.trait_flags & TraitFlags.COMPOSITE)

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, cache: special_cache = None) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve composite ring trait constraints."""
		return CompRing(node, d, base_d=cache.base_d if cache is not None else 0, bases=cache.bases if cache is not None else None)

	def _init_cache_(self) -> special_cache:
		return special_cache()

	def _init_promote_cache_(self) -> special_cache:
		return special_cache(BaseList(self.domain, self.base_d, [], self.bases), self.bases is None)

	def _fill_cache_with_full_chain_(self) -> special_cache:
		from .PolyEngine import CalcFullBaseChain
		full_base_chain, _ = CalcFullBaseChain(self.wrappernode, self.bases, novarmap = True)
		cache = special_cache(full_base_chain)
		cache.base_d = self.base_d
		return cache

	def _init_comcache_for_unary_op_(self) -> special_cache:
		comcache = special_cache(self.bases)
		comcache.last = None
		comcache.base_d = self.base_d
		return comcache

	def _special_align_bases_(self, bases1: BaseList, bases2: BaseList, traits: TraitFlags) -> tuple[BaseList, BaseList, callable]:
		"""
		Hook for trait-specific base-chain realignment during promotion checks.
		Returns (aligned_bases1, aligned_bases2, optional_subst_operator).
		"""
		return bases1, bases2, None

	def _pre_check_promote_(self, other: Ring, chkflags: RingCheckFlags) -> tuple[special_cache, special_cache, special_cache, DomainLevel, callable]:
		"""
		Executes a topological zip operation to align multi-variable base chains.
		Why: Prevents dimension mismatch (e.g., adding a polynomial in 'x' to a polynomial in 'y') 
		by verifying the structural isomorphism of both operands' BaseLists.
		"""
		if self.bases is None and other.bases is None:
			return special_cache(None, True), special_cache(None, True), self._init_comcache_for_unary_op_(), self.domain, None

		subst_oper = None
		head1 = BaseList(self.domain, self.base_d, [], self.bases)
		head2 = BaseList(other.domain, other.base_d, [], other.bases)
		llist, rlist = BaseList.zip(head1, head2, self.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.DIVISION) if chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT else 0)
		if chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT:
			llist, rlist, subst_oper = self._special_align_bases_(llist, rlist, self.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.DIVISION))
		verify(llist is not None and rlist is not None and llist == rlist, AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)
		domain = llist.domain

		if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_REPORT:
			if llist.next is not None and rlist.next is not None:
				verify(llist.next == rlist.next, AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)
				verify((chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT) and (self.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.DIVISION)), \
					AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)

		if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_VERBOSE:
			if llist.next is not None:
				verify(BaseList.equal_list(head1, head2, end=llist), AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)
			if rlist.next is not None:
				verify(BaseList.equal_list(head2, head1, end=rlist), AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)

		bcom = get_trait_with_domain(domain, TraitFlags.COMPOSITE)
		lcache = special_cache(llist, llist.next is None) if bcom else None
		rcache = special_cache(rlist, rlist.next is None) if bcom else None

		if llist is head1 and rlist is head2:
			comcache = special_cache(None)
			comcache.last = None
		elif rlist.next is None:
			comcache = special_cache(other.bases)
			comcache.last = rlist
		else: # if llist.next is None
			comcache = special_cache(self.bases)
			comcache.last = llist
		comcache.base_d = self.base_d

		if (chkflags & RingCheckFlags.STRICT_ALIGNMENT) and not (chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT):
			if llist.next is not None or rlist.next is not None:
				comcache.status_flags |= SpecialCacheStatus.ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED

		return lcache, rcache, comcache, domain, subst_oper

	def _transfer_domain_level_(self, d: DomainLevel) -> Ring:
		"""
		Forcibly morphs the outer safety domain boundary if the inner node complies with the target level constraints.
		Re-evaluates the resulting core node's capabilities to preserve specialized structural traits upon re-wrapping.
		"""
		if self.domain == d:
			return self
		res, cache = AlgebraicWrapper._dispatch_fallback_(self.wrappernode, self._init_cache_())
		bases = BaseList.hinge(self.bases, cache.bases)
		# Likely for base domain concerns, the following is not always satisfied
		# verify(res.domain<=d,AlgebraError.DOMAIN_CONFLICT,self,d)
		target_domain_comp = get_trait_with_domain(d, TraitFlags.COMPOSITE)
		# Late-bind the container utility to polymorphicly regenerate the correct shell type
		from .RingUtils import wrap_up_with_container
		if not target_domain_comp:
			verify(res.domain <= d, AlgebraError.DOMAIN_CONFLICT, self, d)
			return wrap_up_with_container(res, d)
		while bases is not None and bases.domain != d:
			bases = bases.next
		verify(bases is not None, AlgebraError.DOMAIN_CONFLICT, self, d)
		return wrap_up_with_container(res, d, base_d=bases.base_d, bases=bases.next)

	def _can_transfer_to_level_(self, d: DomainLevel) -> bool:
		"""Queries whether the inner simplified entity can legally reside within a specified domain boundary."""
		if self.domain == d:
			return True
		res, cache = AlgebraicWrapper._dispatch_fallback_(self.wrappernode, self._init_cache_())
		bases = BaseList.hinge(self.bases, cache.bases)
		target_domain_comp = get_trait_with_domain(d, TraitFlags.COMPOSITE)
		if not target_domain_comp:
			return res.domain <= d
		while bases is not None and bases.domain != d:
			bases = bases.next
		return bases is not None

class EuclideanCompRing(EuclideanRing, CompRing):
	"""
	A specialized algebraic shell hybridizing Euclidean domain behaviors with a composite topology.
	Why: Utilizes C3 Method Resolution Order (MRO) to act as the primary type-safety 
	container for high-level polynomial ring elements (POLY).
	"""
	def __init__(self, node: AlgebraicWrapper, d: DomainLevel, **kargs):
		super().__init__(node=node, d=d, **kargs)

	def _specified_check_(self, other: EuclideanCompRing) -> bool:
		"""Cascades capability verification down the MRO chain to validate joint Euclidean and composite properties."""
		return super()._specified_check_(other)

	def _special_align_bases_(self, bases1: BaseList, bases2: BaseList, traits: TraitFlags) -> tuple[BaseList, BaseList, callable]:
		"""
		Applies the algebraic axiom that every Division Ring (Field) is a trivial Euclidean Domain.
		Descends to the deepest common DIVISION node and substitutes divmod(a, b) with (a / b, 0).
		"""
		last1, last2 = BaseList.zip(bases1, bases2, TraitFlags.DIVISION, True)
		return last1, last2, None if last1 is bases1 else (lambda a, b: (a/b, a._gen_zero_node_()))

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, cache: special_cache = None) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve Euclidean composite traits."""
		return EuclideanCompRing(node, d, base_d=cache.base_d if cache is not None else 0, bases=cache.bases if cache is not None else None)

class DivisionCompRing(DivisionRing, CompRing):
	"""
	A specialized algebraic shell hybridizing field-wise division traits with a composite topology.
	Why: Utilizes C3 MRO to act as the primary type-safety container for high-level 
	rational function fraction elements (FRAC).
	"""
	def __init__(self, node: AlgebraicWrapper, d: DomainLevel, **kargs):
		super().__init__(node=node, d=d, **kargs)

	def _specified_check_(self, other: DivisionCompRing) -> bool:
		"""Cascades capability verification down the MRO chain to validate joint division and composite properties."""
		return super()._specified_check_(other)

	def _special_align_bases_(self, bases1: BaseList, bases2: BaseList, traits: TraitFlags) -> tuple[BaseList, BaseList, callable]:
		"""
		Descends to the deepest common DIVISION node along the aligned base chains
		to enable exact field division at the lowest compatible composite tier.
		"""
		last1, last2 = BaseList.zip(bases1, bases2, TraitFlags.DIVISION, True)
		return last1, last2, None

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, cache: special_cache = None) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve division composite traits."""
		return DivisionCompRing(node, d, base_d=cache.base_d if cache is not None else 0, bases=cache.bases if cache is not None else None)
