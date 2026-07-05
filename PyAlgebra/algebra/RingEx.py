# =========================================================
# FILE: RingEx.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, DEBUG_LEVEL, DebugLevel
from .RingType import EuclideanTrait, DivisionTrait
from .Ring import Ring, RingCheckFlags
from .DomainLevel import DomainLevel, get_trait_with_domain
from .AlgebraicWrapper import AlgebraicWrapper
from .TraitFlags import TraitFlags
from .NilType import NilType
from .SpecialCache import special_cache, SpecialCacheStatus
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
		r1_pro, r2_pro, cache = Ring._check_and_promote_(self, other, RingCheckFlags.PROMOTE_WITH_TRAIT)
		verify(bool(r2_pro), AlgebraError.DIVIDE_BY_ZERO, self, other)
		if not r1_pro:
			return self, self
		quotient, reminder = r1_pro.__divmod__(r2_pro)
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
		r1_pro, r2_pro, cache = Ring._check_and_promote_(self, other, RingCheckFlags.PROMOTE_WITH_TRAIT)
		verify(bool(r2_pro), AlgebraError.DIVIDE_BY_ZERO, self, other)
		if not r1_pro:
			return self
		res = r1_pro / r2_pro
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
	def __init__(self, node: AlgebraicWrapper, d: DomainLevel, base_d: DomainLevel, bases=None, **kargs):
		super().__init__(node=node, d=d, **kargs)
		self.trait_flags |= TraitFlags.COMPOSITE
		self.base_d = base_d
		self.bases = bases

	def __iter__(self):
		if self.bases is not None:
			pro = AlgebraicWrapper._dispatch_promotion_(self.wrappernode, self.domain, special_cache(self.bases))
		else:
			pro = self.wrappernode
		return pro.__iter__()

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

	def _init_comcache_for_unary_op_(self) -> special_cache:
		comcache = special_cache(self.bases)
		comcache.last = None
		comcache.base_d = self.base_d
		return comcache

	def _pre_check_promote_(self, other: Ring, chkflags: RingCheckFlags) -> tuple[special_cache, special_cache, special_cache, DomainLevel]:
		"""
		Executes a topological zip operation to align multi-variable base chains.
		Why: Prevents dimension mismatch (e.g., adding a polynomial in 'x' to a polynomial in 'y') 
		by verifying the structural isomorphism of both operands' BaseLists.
		"""
		if self.bases is None and other.bases is None:
			return self._init_cache_(), self._init_cache_(), self._init_comcache_for_unary_op_(), self.domain

		llist, rlist = BaseList.zip(self.bases, other.bases, \
			self.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.DIVISION) if chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT else 0, \
			BaseList(self.wrappernode.domain, self.wrappernode.base_d if self.wrappernode.trait_flags & TraitFlags.COMPOSITE else 0), \
			BaseList(other.wrappernode.domain, other.wrappernode.base_d if other.wrappernode.trait_flags & TraitFlags.COMPOSITE else 0))

		if DEBUG_LEVEL >= DebugLevel.DEBUG_REPORT:
			if llist is not None or rlist is not None:
				verify(llist is not None and rlist is not None and llist == rlist, AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)
				if llist.next is not None and rlist.next is not None:
					verify(llist.next == rlist.next, AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)
					if (not (chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT)) or (not (self.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.DIVISION))):
						verify(llist.next.next is None or rlist.next.next is None, AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)

		if DEBUG_LEVEL >= DebugLevel.DEBUG_VERBOSE:
			if llist is not None:
				verify(BaseList.equal_list(self.bases, other.bases, end=llist), AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)
			if rlist is not None:
				verify(BaseList.equal_list(other.bases, self.bases, end=rlist), AlgebraError.RING_COMPUTE_CHECK_FAILED, self, other)

		lcache = special_cache(llist.next if llist is not None else None, True if llist is None or llist.next is None else False)
		rcache = special_cache(rlist.next if rlist is not None else None, True if rlist is None or rlist.next is None else False)

		if llist is None and rlist is None:
			comcache = special_cache(None)
			comcache.last = None
		elif rlist is not None and rlist.next is None:
			comcache = special_cache(other.bases)
			comcache.last = rlist
		else:
			comcache = special_cache(self.bases)
			comcache.last = llist
		comcache.base_d = self.base_d

		if (chkflags & RingCheckFlags.STRICT_ALIGNMENT) and not (chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT):
			if llist is not None and rlist is not None:
				if llist.next is not None or rlist.next is not None:
					comcache.status_flags |= SpecialCacheStatus.ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED

		return lcache, rcache, comcache, self.domain if llist is None else self.wrappernode.domain if llist.next is None else llist.next.domain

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
		return wrap_up_with_container(res, d, base_d=bases.base_d, bases=bases)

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

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, cache: special_cache = None) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve division composite traits."""
		return DivisionCompRing(node, d, base_d=cache.base_d if cache is not None else 0, bases=cache.bases if cache is not None else None)
