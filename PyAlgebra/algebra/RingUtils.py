# =========================================================
# FILE: RingUtils.py
# =========================================================
from __future__ import annotations

def _wrap_up_with_container_(node, d: DomainLevel, *args, **kargs) -> Ring:
	"""
	Finalizes the algebraic pipeline by encapsulating a raw kernel node inside its appropriate container shell.
	Why: Acts as the Type Erasure boundary. It queries O(1) static domain capability vtables 
	to resolve joint trait and composite structural constraints, dynamically instantiating 
	the correct polymorphic shell without exposing kernel details to the caller.
	"""
	from .TraitFlags import TraitFlags
	from .DomainLevel import get_trait_with_domain

	# Executes O(1) bitmap queries to harvest structural capability constraints
	eucr = get_trait_with_domain(d, TraitFlags.EUCLIDEAN)
	divr = get_trait_with_domain(d, TraitFlags.DIVISION)
	comr = get_trait_with_domain(d, TraitFlags.COMPOSITE)

	# Routes the element using a deterministic dual-layer structural decision matrix
	if comr:
		if eucr:
			from .RingEx import EuclideanCompRing
			return EuclideanCompRing(node, d, *args, **kargs)
		elif divr:
			from .RingEx import DivisionCompRing
			return DivisionCompRing(node, d, *args, **kargs)
		else:
			from .RingEx import CompRing
			return CompRing(node, d, *args, **kargs)
	else:
		if eucr:
			from .RingEx import EuclideanRing
			return EuclideanRing(node, d, *args, **kargs)
		elif divr:
			from .RingEx import DivisionRing
			return DivisionRing(node, d, *args, **kargs)
		else:
			from .Ring import Ring
			return Ring(node, d, *args, **kargs)

def wrap_up_with_container(node, d: DomainLevel, *args, **kargs) -> Ring:
	"""
	Public container-wrapping entry point that optionally executes maximal structural collapse (fallback)
	before sealing the raw kernel inside its polymorphic Ring shell.
	Invariant: When `do_fallback=True`, guarantees the resulting shell strictly holds a maximally 
	collapsed wrappernode with the `UNFALLBACK` flag cleared.
	"""
	from .AlgebraicWrapper import AlgebraicWrapper
	from .AlgebraError import AlgebraError
	from .Utility import verify
	from .TraitFlags import TraitFlags
	do_fallback = kargs.pop("do_fallback", False)
	if not do_fallback:
		return _wrap_up_with_container_(node, d, *args, **kargs)
	base_d = kargs.pop("base_d", 0)
	r = _wrap_up_with_container_(node, d, *args, base_d = base_d if base_d!=0 else (node.base_d if node.trait_flags & TraitFlags.COMPOSITE else 0), **kargs)
	cache = r._init_comcache_for_unary_op_()
	snode, rescache = AlgebraicWrapper._dispatch_fallback_(node, r._init_cache_())
	if cache is not None:
		if cache.bases is None:
			verify(node.domain == d and (node.trait_flags & TraitFlags.COMPOSITE), AlgebraError.DOMAIN_NOT_ALIGNED, node)
		cache.link(rescache)
	return r._gen_ring_(snode, d, cache)
