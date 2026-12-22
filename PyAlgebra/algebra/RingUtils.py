# =========================================================
# FILE: RingUtils.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify

_RING_CLASS_LUT = None
_COMPOSITE_FLAG = None
_DISPATCH_FALLBACK = None

def _init_ring_class_lut() -> None:
	global _RING_CLASS_LUT, _COMPOSITE_FLAG, _DISPATCH_FALLBACK
	from .Ring import Ring
	from .RingEx import EuclideanRing, DivisionRing, EuclideanCompRing, DivisionCompRing
	from .TraitFlags import TraitFlags
	from .AlgebraicWrapper import AlgebraicWrapper

	_RING_CLASS_LUT = [
		Ring,               # 0: DomainLevel.NIL
		EuclideanRing,      # 1: DomainLevel.INT
		DivisionRing,       # 2: DomainLevel.RAT
		DivisionRing,       # 3: DomainLevel.CPLX
		EuclideanCompRing,  # 4: DomainLevel.POLY
		DivisionCompRing,   # 5: DomainLevel.FRAC
	]

	_COMPOSITE_FLAG = TraitFlags.COMPOSITE
	_DISPATCH_FALLBACK = AlgebraicWrapper._dispatch_fallback_

def _wrap_up_with_container_(node, d: DomainLevel, *args, **kargs) -> Ring:
	"""
	Finalizes the algebraic pipeline by encapsulating a raw kernel node inside its appropriate container shell.
	Why: Acts as the Type Erasure boundary. It queries O(1) static domain capability vtables 
	to resolve joint trait and composite structural constraints, dynamically instantiating 
	the correct polymorphic shell without exposing kernel details to the caller.
	"""
	# Executes O(1) bitmap queries to harvest structural capability constraints
	return _RING_CLASS_LUT[d](node, d, *args, **kargs)

def wrap_up_with_container(node, d: DomainLevel, *args, **kargs) -> Ring:
	"""
	Public container-wrapping entry point that optionally executes maximal structural collapse (fallback)
	before sealing the raw kernel inside its polymorphic Ring shell.
	Invariant: When `do_fallback=True`, guarantees the resulting shell strictly holds a maximally 
	collapsed wrappernode with the `UNFALLBACK` flag cleared.
	"""
	if _RING_CLASS_LUT is None:
		_init_ring_class_lut()

	do_fallback = kargs.pop("do_fallback", False)
	if not do_fallback:
		return _wrap_up_with_container_(node, d, *args, **kargs)
	base_d = kargs.pop("base_d", 0)
	r = _wrap_up_with_container_(node, d, *args, base_d = base_d if base_d!=0 else (node.base_d if node.trait_flags & _COMPOSITE_FLAG else 0), **kargs)
	cache = r._init_comcache_for_unary_op_()
	snode, rescache = _DISPATCH_FALLBACK(node, r._init_cache_())
	if cache is not None:
		if cache.bases is None:
			verify(node.domain == d and (node.trait_flags & _COMPOSITE_FLAG), AlgebraError.DOMAIN_NOT_ALIGNED, node)
		cache.link(rescache)
	return r._gen_ring_(snode, d, cache)
