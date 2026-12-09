# =========================================================
# FILE: Ring.py
# =========================================================
from __future__ import annotations
from .AlgebraError import *
from .Utility import *
from .RingType import RingType
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperFlags import WrapperFlags
from .DomainLevel import *
from .NilType import NilType
from .SpecialCache import special_cache, SpecialCacheStatus
from .CommStruct import IdentityLRUCache
from .FlagsEnum import FlagsEnum

class RingCheckFlags(FlagsEnum):
	PROMOTE_WITH_TRAIT = auto()
	STRICT_ALIGNMENT   = auto()

class Ring(RingType):
	"""
	The outer mathematical shell implementing the Pimpl (Pointer to Implementation) idiom.
	Why: Acts as a strict type-safety firewall. It isolates the dynamic dispatch and 
	topological alignment logic from the raw algebraic kernels, ensuring that all 
	binary operations are homomorphically valid before execution.
	"""

	# Directly instantiate the generic template cache (zero circular imports!)
	_TOP_LEVEL_PROMOTE_CACHE = IdentityLRUCache(capacity=16)

	# Class-level canonical constant register (Flyweight Singleton)
	_CANONICAL_INT_ONE: AlgebraicWrapper = None

	@classmethod
	def _get_canonical_int_one_(cls) -> AlgebraicWrapper:
		"""
		Returns the globally shared, immutable IntType(1) base kernel.
		Guarantees the UNFALLBACK lifecycle flag is permanently stripped on cold start.
		"""
		if cls._CANONICAL_INT_ONE is None:
			from .TypeFactory import TypeFactory
			node = TypeFactory.create(DomainLevel.INT, 1)
			# Permanently clear UNFALLBACK: unity is intrinsically canonical and irreducible
			node.flags &= ~WrapperFlags.UNFALLBACK
			cls._CANONICAL_INT_ONE = node
		return cls._CANONICAL_INT_ONE

	def __init__(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, **kargs):
		super().__init__()
		self.flags = 0
		self.trait_flags = 0
		self.domain = d
		self.wrappernode = node

	def __repr__(self) -> str:
		return self.wrappernode.__repr__()

	# --- Fundamental Operators ---

	def __add__(self, other: Ring) -> Ring:
		"""
		Executes homomorphic ring addition.
		Why: Intercepts the operation to enforce topological alignment (promotion) between 
		operands. Post-calculation, it triggers a maximal collapse (fallback) to reclaim 
		memory and maintain the lowest possible structural complexity.
		"""
		r1_pro, r2_pro, cache = Ring._check_and_promote_(self, other)
		if not r2_pro:
			return self
		elif not r1_pro:
			return other
		res = r1_pro + r2_pro
		res, rescache = AlgebraicWrapper._dispatch_fallback_(res, self._init_cache_())
		if cache is not None:
			cache.link(rescache)
		else:
			verify(res.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self, other)
		return self._gen_ring_(res, self.domain, cache)

	def __sub__(self, other: Ring) -> Ring:
		"""
		Executes homomorphic ring subtraction.
		Why: Mirrors the addition pipeline, ensuring strict domain boundaries and 
		triggering O(1) identity shortcuts when interacting with Nil annihilators.
		"""
		if self is other:
			verify(self.domain == other.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self, other)
			verify(self.trait_flags == other.trait_flags, AlgebraError.TRAIT_NOT_ALIGNED, self, other)
			verify(self._specified_check_(other), AlgebraError.TRAIT_NOT_ALIGNED, self, other)
			if not (self.trait_flags & TraitFlags.COMPOSITE):
				verify(self.wrappernode.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self)
			if not (other.trait_flags & TraitFlags.COMPOSITE):
				verify(other.wrappernode.domain <= other.domain, AlgebraError.DOMAIN_NOT_ALIGNED, other)
			return self.zero()

		r1_pro, r2_pro, cache = Ring._check_and_promote_(self, other)
		if not r2_pro:
			return self
		elif not r1_pro:
			res = -r2_pro
		else:
			res = r1_pro - r2_pro
		res, rescache = AlgebraicWrapper._dispatch_fallback_(res, self._init_cache_())
		if cache is not None:
			cache.link(rescache)
		else:
			verify(res.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self, other)
		return self._gen_ring_(res, self.domain, cache)

	def __mul__(self, other: Ring) -> Ring:
		"""
		Executes homomorphic ring multiplication.
		Why: Aligns calculation layers and short-circuits zero annihilation instantly, 
		preventing deep AST traversals when multiplying by a logical zero.
		"""
		r1_pro, r2_pro, cache = Ring._check_and_promote_(self, other)
		if not r2_pro:
			return other
		elif not r1_pro:
			return self
		elif self.is_one():
			return other
		elif other.is_one():
			return self
		res = r1_pro * r2_pro
		res, rescache = AlgebraicWrapper._dispatch_fallback_(res, self._init_cache_())
		if cache is not None:
			cache.link(rescache)
		else:
			verify(res.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self, other)
		return self._gen_ring_(res, self.domain, cache)

	def __neg__(self) -> Ring:
		"""
		Delegates additive inversion to the active payload element.
		Why: Enforces directional trait constraints via the polymorphic dispatch slot 
		before allowing the unary transformation to mutate the inner kernel.
		"""
		verify(self._specified_check_(self), AlgebraError.TRAIT_NOT_ALIGNED, self)
		if not self.wrappernode:
			return self
		cache = self._init_comcache_for_unary_op_()
		res = -self.wrappernode
		res, rescache = AlgebraicWrapper._dispatch_fallback_(res, self._init_cache_())
		if cache is not None:
			cache.link(rescache)
		else:
			verify(res.domain <= self.domain, AlgebraError.DOMAIN_NOT_ALIGNED, self)
		return self._gen_ring_(res, self.domain, cache)

	def __eq__(self, other: Ring) -> bool:
		"""
		Verifies strict mathematical equality between two ring elements.
		Why: Forces both operands into their maximally collapsed, canonical forms 
		before performing a structural comparison, preventing false negatives caused 
		by unreduced fractions or unnormalized polynomials.
		"""
		if self is other:
			return True
		verify(not (self.wrappernode.flags & WrapperFlags.UNFALLBACK), AlgebraError.BAD_DEMOTION, self, other)
		verify(not (other.wrappernode.flags & WrapperFlags.UNFALLBACK), AlgebraError.BAD_DEMOTION, self, other)
		if self.wrappernode.domain != other.wrappernode.domain:
			return False
		r1_pro, r2_pro, cache = Ring._check_and_promote_(self, other, RingCheckFlags.STRICT_ALIGNMENT)
		if cache is not None and (cache.status_flags & SpecialCacheStatus.ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED):
			return False
		if not r1_pro:
			return not r2_pro
		elif not r2_pro:
			return not r1_pro
		return r1_pro == r2_pro

	def __bool__(self) -> bool:
		"""Proxies truthiness directly down to the internal wrapped mathematical element."""
		return bool(self.wrappernode)

	# --- Algebraic Reduction Support ---

	def _get_div_struct_(self) -> div_struct:
		"""
		Retrieves the fractional decomposition descriptor (numerator/denominator builders and combinators)
		for the underlying algebraic domain, promoting the inner node to the shell's target level first.
		"""
		return self.promote_to_top_level()._get_div_struct_() if has_div_element(self.domain) else None

	def _get_num_den_(self) -> div_num_den:
		"""
		Extracts the canonical numerator and denominator components from the promoted inner kernel
		to support content extraction and GCD reduction across nested polynomial rings.
		"""
		return self.promote_to_top_level()._get_num_den_() if has_div_element(self.domain) else None

	def is_unit(self) -> bool:
		"""Delegates multiplicative unit verification (invertibility in the base ring) to the inner kernel."""
		return self.wrappernode.is_unit()

	# --- Special Ring Element ---

	def zero(self) -> Ring:
		"""
		Constructs the canonical additive identity element (0) wrapped inside a matching Ring shell.
		Preserves the current domain boundary and topological `BaseList` chain.
		"""
		node = self.wrappernode.zero()
		if node is None:
			node = NilType()
		cache = self._fill_cache_with_full_chain_()
		return self._gen_ring_(node, self.domain, cache)

	def one(self) -> Ring:
		"""
		Constructs the canonical multiplicative identity element (1) wrapped inside a matching Ring shell.
		Binds the globally shared canonical integer unity singleton when no custom kernel unity is defined.
		"""
		node = self.wrappernode.one()
		if node is None:
			# Directly bind the sealed, zero-overhead canonical integer unity singleton
			node = Ring._get_canonical_int_one_()
		cache = self._fill_cache_with_full_chain_()
		return self._gen_ring_(node, self.domain, cache)

	def is_one(self) -> bool:
		"""
		Evaluates whether the wrapped algebraic element is strictly equal to multiplicative unity (1).
		Delegates directly to the inner maximally collapsed `wrappernode`.
		"""
		return self.wrappernode.is_one()

	# --- Transformation and Demotion ---

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL, cache: special_cache = None) -> Ring:
		"""Virtual factory method to instantiate a new Ring container with explicit domain constraints."""
		return Ring(node, d)

	def _init_cache_(self) -> special_cache:
		return None

	def _init_promote_cache_(self) -> special_cache:
		return None

	def _fill_cache_with_full_chain_(self) -> special_cache:
		return None

	def _init_comcache_for_unary_op_(self) -> special_cache:
		return None

	def _pre_check_promote_(self, other: Ring, chkflags: RingCheckFlags) -> tuple[special_cache, special_cache, special_cache, DomainLevel]:
		"""Calculates the Least Upper Bound (LUB / join) domain in the coercion lattice for upward promotion."""
		lcd = max(self.wrappernode.domain, other.wrappernode.domain)
		if chkflags & RingCheckFlags.PROMOTE_WITH_TRAIT:
			lcd = get_domain_with_trait(lcd, self.trait_flags)
		return None, None, None, lcd

	def _specified_check_(self, other: Ring) -> bool:
		"""Defensive capability verification slot; acts as a standard passthrough hook for the base Ring."""
		return True

	def promote_to_top_level(self) -> AlgebraicWrapper:
		"""
		Escalates the inner wrapper to its maximum domain level with identity-cached acceleration.
		"""
		cached_node = Ring._TOP_LEVEL_PROMOTE_CACHE.get(self)
		if cached_node is not None:
			# TRACE_LOG(WarningLevel.INFO, "cache hit in _TOP_LEVEL_PROMOTE_CACHE: Ring.promote_to_top_level")
			return cached_node
		# Cache miss: compute and anchor into the LRU pool
		pro_node = AlgebraicWrapper._dispatch_promotion_(self.wrappernode, self.domain, self._init_promote_cache_())
		Ring._TOP_LEVEL_PROMOTE_CACHE.put(self, pro_node)
		return pro_node

	@staticmethod
	def _check_and_promote_(r1: Ring, r2: Ring, chkflags: RingCheckFlags = 0) -> tuple[AlgebraicWrapper, AlgebraicWrapper, special_cache]:
		"""
		Analyzes domain levels and promotes the lower operand to match the higher topological level.
		Why: Guarantees that binary operations only occur between structurally isomorphic 
		kernels. Conditionally applies O(1) algebraic trait verification to bypass 
		expensive lookup tables for standard operations.
		"""
		verify(r1.domain == r2.domain, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)
		verify(r1.trait_flags == r2.trait_flags, AlgebraError.TRAIT_NOT_ALIGNED, r1, r2)

		if not (r1.trait_flags & TraitFlags.COMPOSITE):
			verify(r1.wrappernode.domain <= r1.domain, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)
			verify(r2.wrappernode.domain <= r2.domain, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)

		verify(r1._specified_check_(r2), AlgebraError.TRAIT_NOT_ALIGNED, r1, r2)

		nil_involved = (r1.wrappernode.domain == DomainLevel.NIL or r2.wrappernode.domain == DomainLevel.NIL)
		if nil_involved:
			return r1.wrappernode, r2.wrappernode, r1._init_comcache_for_unary_op_() if r1.wrappernode else r2._init_comcache_for_unary_op_()

		cache1, cache2, comcache, lcd = r1._pre_check_promote_(r2, chkflags)
		if cache1 is not None or cache2 is not None:
			verify(cache1 is not None and cache2 is not None and comcache is not None, AlgebraError.RING_COMPUTE_CHECK_FAILED, r1, r2)

			# Bypass promotion if the inner check function detects non-alignment on ring objects
			if comcache.status_flags & SpecialCacheStatus.ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED:
				return r1.wrappernode, r2.wrappernode, comcache
		else:
			verify(lcd >= 0 and lcd <= r1.domain, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)

		r1_pro = AlgebraicWrapper._dispatch_promotion_(r1.wrappernode, lcd, cache1)
		r2_pro = AlgebraicWrapper._dispatch_promotion_(r2.wrappernode, lcd, cache2)

		verify(r1_pro.domain == lcd and r2_pro.domain == lcd, AlgebraError.DOMAIN_NOT_ALIGNED, r1_pro, r2_pro)
		verify(r1_pro.trait_flags == r2_pro.trait_flags, AlgebraError.TRAIT_NOT_ALIGNED, r1, r2)
		return r1_pro, r2_pro, comcache

	def _transfer_domain_level_(self, d: DomainLevel) -> Ring:
		"""
		Forcibly morphs the outer safety domain boundary if the inner node complies with the target constraints.
		Why: Re-evaluates the resulting core node's capabilities to preserve specialized 
		structural traits (e.g., Euclidean) upon re-wrapping via the RingUtils factory.
		"""
		if self.domain == d:
			return self
		res, _ = AlgebraicWrapper._dispatch_fallback_(self.wrappernode, self._init_cache_())
		verify(res.domain <= d, AlgebraError.DOMAIN_CONFLICT, self, d)
		# Late-bind the container utility to polymorphicly regenerate the correct shell type
		from .RingUtils import wrap_up_with_container
		return wrap_up_with_container(res, d)

	def _get_real_level_(self) -> DomainLevel:
		"""Unwraps the internal expression element to evaluate its exact simplified mathematical domain."""
		verify(not (self.wrappernode.flags & WrapperFlags.UNFALLBACK), AlgebraError.BAD_DEMOTION, self)
		return self.wrappernode.domain

	def _can_transfer_to_level_(self, d: DomainLevel) -> bool:
		"""Queries whether the inner simplified entity can legally reside within a specified domain boundary."""
		return self._get_real_level_() <= d
