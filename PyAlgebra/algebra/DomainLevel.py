from enum import IntEnum, auto
from .TraitFlags import *

class DomainLevel(IntEnum):
	"""
	Defines the discrete hierarchy of the algebraic coercion tower.
	Used to evaluate algebraic dominance and drive the type promotion pipeline.
	"""
	NIL = 0           # The trivial zero ring (annihilator element)
	INT = auto()      # The ring of integers (Z)
	RAT = auto()      # The field of rational fractions (Q)
	CPLX = auto()     # The quadratic extension field of rationals (Q(i))
	POLY = auto()     # The polynomial ring extension over a base domain (R[x])
	FRAC = auto()     # The field of fractions / rational functions (R(x))

MAX_DOMAIN_LEVEL=DomainLevel.FRAC
MIN_DOMAIN_LEVEL=DomainLevel.NIL

# Maps specific structural tiers to their highest guaranteed algebraic capabilities
trait_dict={
	DomainLevel.INT:TraitFlags.EUCLIDEAN,
	DomainLevel.RAT:TraitFlags.DIVISION,
	DomainLevel.CPLX:TraitFlags.DIVISION,
	# Polynomial ring supports Euclidean division over its terms while exhibiting a composite topology
	DomainLevel.POLY:TraitFlags.EUCLIDEAN|TraitFlags.COMPOSITE,
	# Fraction field supports field division over its components while exhibiting a composite topology
	DomainLevel.FRAC:TraitFlags.DIVISION|TraitFlags.COMPOSITE
}

# Pre-computed lookup tables storing directional coercion jumps for traits
euclidean_list=None
division_list=None
composite_list=None

euclidean_offset_list=None
division_offset_list=None
composite_offset_list=None

def get_trait_with_domain(d, trait) -> bool:
	"""
	Performs an O(1) bitmap lookup to check if a specific domain level naturally supports a given trait.
	Supports composite verification by scanning overlapping algebraic bitmasks.
	"""
	if trait&TraitFlags.EUCLIDEAN:
		return euclidean_list[d]
	elif trait&TraitFlags.DIVISION:
		return division_list[d]
	elif trait&TraitFlags.COMPOSITE:
		return composite_list[d]
	return False

def get_domain_with_trait(start,trait):
	"""
	Queries the offset lookup tables to find the closest higher domain that satisfies the required trait.
	Returns the accelerated target domain level, or the start domain if no jump is required.
	"""
	if trait&TraitFlags.EUCLIDEAN:
		return euclidean_offset_list[start]
	elif trait&TraitFlags.DIVISION:
		return division_offset_list[start]
	elif trait&TraitFlags.COMPOSITE:
		return composite_offset_list[start]
	return start

def setup_trait_list(trait):
	"""
	Generates dual optimized lookup tables: a boolean capability map and a contiguous offset coercion map.
	Employs a backward propagation scan to populate structural dominance jump vectors using bitwise mask matching.
	"""
	l = [False] * (MAX_DOMAIN_LEVEL.value + 1)
	loff = [-1] * (MAX_DOMAIN_LEVEL.value + 1)
	for key, value in trait_dict.items():
		# Replaced equality matching with bitwise overlapping checks to accommodate composite rings
		if value & trait:
			l[key]=True
			loff[key]=0
	index=-1
	for i in range(len(loff) - 1, -1, -1):
		if loff[i]==0:
			index=i
		loff[i]=index
	return l, loff

# One-time static bootstrap initialization for the algebraic vtables
if euclidean_list is None or division_list is None or composite_list is None:
	euclidean_list, euclidean_offset_list = setup_trait_list(TraitFlags.EUCLIDEAN)
	division_list, division_offset_list = setup_trait_list(TraitFlags.DIVISION)
	composite_list, composite_offset_list = setup_trait_list(TraitFlags.COMPOSITE)

# Verification logic
if __name__ == "__main__":
	print("Test values of Enum DomainLevel...")
	# Formats and outputs the raw underlying enumeration integers for diagnostic verification
	print(DomainLevel.NIL.value)
	print(DomainLevel.INT.value)
	print(DomainLevel.RAT.value)
	print(DomainLevel.CPLX.value)
	print(DomainLevel.POLY.value)
	print(DomainLevel.FRAC.value)
