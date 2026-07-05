# =========================================================
# FILE: RingUtils.py
# =========================================================
from __future__ import annotations

def wrap_up_with_container(node, d: DomainLevel, *args) -> Ring:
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
			return EuclideanCompRing(node, d, *args)
		elif divr:
			from .RingEx import DivisionCompRing
			return DivisionCompRing(node, d, *args)
		else:
			from .RingEx import CompRing
			return CompRing(node, d, *args)
	else:
		if eucr:
			from .RingEx import EuclideanRing
			return EuclideanRing(node, d)
		elif divr:
			from .RingEx import DivisionRing
			return DivisionRing(node, d)
		else:
			from .Ring import Ring
			return Ring(node, d)
