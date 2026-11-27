# =========================================================
# FILE: DomainLevel.py
# =========================================================
from enum import IntEnum, auto
from .TraitFlags import *

class DomainLevel(IntEnum):
	"""
	Defines the discrete, strictly ordered hierarchy of the algebraic coercion tower.
	Why: Acts as the primary topological index for the TypeGraph adjacency matrix, 
	enabling O(1) resolution of structural dominance and coercion routing.
	"""
	NIL = 0           # The universal annihilator (Zero Ring)
	INT = auto()      # The ring of integers (Z) - Characteristic 0
	RAT = auto()      # The field of rational fractions (Q)
	CPLX = auto()     # The quadratic extension field of rationals (Q(i))
	POLY = auto()     # The polynomial ring extension over a base domain (R[x])
	FRAC = auto()     # The field of fractions / rational functions (R(x))

MAX_DOMAIN_LEVEL=DomainLevel.FRAC
MIN_DOMAIN_LEVEL=DomainLevel.NIL

# Static vtable mapping specific structural tiers to their highest guaranteed algebraic capabilities
trait_dict={
	DomainLevel.INT:TraitFlags.EUCLIDEAN,
	DomainLevel.RAT:TraitFlags.DIVISION,
	DomainLevel.CPLX:TraitFlags.DIVISION,
	# Polynomial rings support Euclidean division while exhibiting a multi-variable composite topology
	DomainLevel.POLY:TraitFlags.EUCLIDEAN|TraitFlags.COMPOSITE,
	# Fraction fields support exact division while exhibiting a multi-variable composite topology
	DomainLevel.FRAC:TraitFlags.DIVISION|TraitFlags.COMPOSITE
}

div_struct_array=[
	DomainLevel.INT,
	DomainLevel.RAT,
	DomainLevel.CPLX,
	DomainLevel.POLY,
	DomainLevel.FRAC
]

# Pre-computed O(1) lookup tables storing directional coercion jumps for specific traits
euclidean_offset_list=None
division_offset_list=None
composite_offset_list=None

trait_list = None
div_struct_map=None

def get_trait_with_domain(d, trait) -> bool:
	"""
	Executes an O(1) bitmap lookup to verify if a domain level naturally supports a given trait.
	Why: Bypasses expensive polymorphic type-checking (isinstance) during high-frequency AST evaluations.
	"""
	return (trait_list[d] & trait) == trait

def aquire_trait(d) -> TraitFlags:
	return trait_list[d]

def get_domain_with_trait(start,trait):
	"""
	Queries the offset lookup tables to find the closest higher domain satisfying the required trait.
	Why: Accelerates the promotion pipeline by calculating the exact topological jump vector in O(1) time.
	"""
	if trait&TraitFlags.EUCLIDEAN:
		return euclidean_offset_list[start]
	elif trait&TraitFlags.DIVISION:
		return division_offset_list[start]
	elif trait&TraitFlags.COMPOSITE:
		return composite_offset_list[start]
	return start

def has_div_element(d):
	return div_struct_map[d]

def setup_trait_list(trait):
	"""
	Generates dual optimized lookup tables: a boolean capability map and a contiguous offset coercion map.
	Why: Employs a backward propagation scan during module initialization to pre-compile 
	structural dominance vectors, ensuring zero-cost abstraction during runtime.
	"""
	loff = [-1] * (MAX_DOMAIN_LEVEL.value + 1)
	for key, value in trait_dict.items():
		# Bitwise overlapping checks accommodate composite rings with multiple orthogonal traits
		if value & trait:
			loff[key]=0
	index=-1
	for i in range(len(loff) - 1, -1, -1):
		if loff[i]==0:
			index=i
		loff[i]=index
	return loff

def setup_trait_map():
	tmap = [0] * (MAX_DOMAIN_LEVEL.value + 1)
	for i in range(0, MAX_DOMAIN_LEVEL.value + 1):
		if i in trait_dict.keys():
			tmap[i] = trait_dict[i]
	return tmap

def setup_div_struct_map():
	div_map = [False] * (MAX_DOMAIN_LEVEL.value + 1)
	for i in range(0, MAX_DOMAIN_LEVEL.value + 1):
		if i in div_struct_array:
			div_map[i] = True
	return div_map

# One-time static bootstrap initialization for the algebraic vtables
if euclidean_offset_list is None or division_offset_list is None or composite_offset_list is None:
	euclidean_offset_list = setup_trait_list(TraitFlags.EUCLIDEAN)
	division_offset_list = setup_trait_list(TraitFlags.DIVISION)
	composite_offset_list = setup_trait_list(TraitFlags.COMPOSITE)

if trait_list is None:
	trait_list = setup_trait_map()

if div_struct_map is None:
	div_struct_map = setup_div_struct_map()

# Verification logic
if __name__ == "__main__":
	print("Test values of Enum DomainLevel...")
	print(DomainLevel.NIL.value)
	print(DomainLevel.INT.value)
	print(DomainLevel.RAT.value)
	print(DomainLevel.CPLX.value)
	print(DomainLevel.POLY.value)
	print(DomainLevel.FRAC.value)
