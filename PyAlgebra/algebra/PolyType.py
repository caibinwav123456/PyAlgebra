# =========================================================
# FILE: PolyType.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, DebugLevel, RuntimeConfig
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import EuclideanCompWrapper
from .RingType import div_struct, div_num_den
from .DomainLevel import DomainLevel, aquire_trait
from .WrapperFlags import WrapperFlags
from .TraitFlags import TraitFlags
from .BaseList import BaseList
from .PolyEngine import *
from .PolyMath import *
from .Reduction import *
from .TypeFactory import TypeFactory
from .TypeGraph import TypeGraph

class PolyType(EuclideanCompWrapper):
	"""
	Concrete representation of a Polynomial Ring Extension (R[x]) at Level 4 (POLY).
	Why: Manages a composite topological DAG. Acts as a Euclidean domain over a 
	specified base ring, enabling multi-variable algebraic geometry computations.
	"""
	def __init__(self, base_d: DomainLevel, coeff_list, var_map, skip_norm = 0):
		super().__init__()
		self.domain = DomainLevel.POLY
		self.base_d = base_d
		# Enforces strict topological alignment between coefficients and the base domain
		vlen = len(var_map)
		verify(all(c.domain == base_d and (not p or len(p) == vlen) for c, p in coeff_list), AlgebraError.DOMAIN_NOT_ALIGNED, coeff_list)
		self.coeff_list = coeff_list
		self.var_map = var_map
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK | ((WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP) & ~skip_norm))
		self.normalize()
		verify(self.coeff_list, AlgebraError.DOMAIN_NOT_ALIGNED, self.coeff_list)
		if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			if len(self.var_map) > 1:
				verify(all(self.var_map[i]<self.var_map[i+1] for i in range(0, len(self.var_map)-1)), AlgebraError.VAR_MAP_NOT_SORTED, self.var_map)
			VerifyAlgebraTree(self)

	def __repr__(self) -> str:
		"""Returns the canonical string representation of R[x]."""
		repr_str = ""
		for c, p in self.coeff_list:
			item_str = f"[{c!r},{p!r}]"
			if not repr_str:
				repr_str = item_str
			else:
				repr_str += f", {item_str}"
		return f"~P([{repr_str}], {self.var_map})"

	def __iter__(self):
		"""
		Yields internal sub-nodes for DAG traversal.
		Why: Required by the CompWrapper interface to allow the PolyEngine to dynamically 
		extract and verify the nested topological BaseList chain.
		"""
		class ItemTag:
			def __init__(self, power, tag):
				self.power = power
				self.tag = tag
		for coeff, exponent in self.coeff_list:
			yield coeff, ItemTag(exponent, 0)

	def _gen_zero_node_(self):
		"""Generates a canonical zero polynomial node sharing the same base domain."""
		return PolyType(self.base_d, [[self.coeff_list[0][0].zero(), ()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)

	def _gen_one_node_(self):
		"""Generates a canonical unity polynomial node sharing the same base domain."""
		return PolyType(self.base_d, [[self.coeff_list[0][0].one(), ()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)

	def __add__(self, other: PolyType) -> PolyType:
		"""Implements standard merge addition over R[x]."""
		# MergeTerms returns UNIFORMED additive result assuming the input pair is UNIFORMED
		if not self:
			return other
		elif not other:
			return self
		coeffs, vmap = PolyMath.MergingAddition(self.coeff_list, other.coeff_list, self.var_map, other.var_map, False)
		return PolyType(self.base_d, coeffs, vmap, WrapperFlags.UNSORTED)

	def __sub__(self, other: PolyType) -> PolyType:
		"""Implements standard merge subtraction over R[x]."""
		# MergeTerms returns UNIFORMED subtractive result assuming the input pair is UNIFORMED
		if not other:
			return self
		elif not self:
			return -other
		elif self is other:
			return self._gen_zero_node_()
		coeffs, vmap = PolyMath.MergingSubtraction(self.coeff_list, other.coeff_list, self.var_map, other.var_map, False)
		return PolyType(self.base_d, coeffs, vmap, WrapperFlags.UNSORTED)

	def __mul__(self, other: PolyType) -> PolyType:
		"""Implements stream multiplication over R[x]."""
		if not self:
			return self
		elif not other:
			return other
		elif self.is_one():
			return other
		elif other.is_one():
			return self
		coeffs, vmap, combined = PolyMath.StreamingMultiplication(self.coeff_list, other.coeff_list, self.var_map, other.var_map, False)
		return PolyType(self.base_d, coeffs, vmap, WrapperFlags.UNSORTED if combined else 0)

	def __neg__(self) -> PolyType:
		"""Computes the exact additive inverse (-R[x]) of the polynomial extension."""
		if not self:
			return self
		coeffs = [[-c, p] for c, p in self.coeff_list]
		return PolyType(self.base_d, coeffs, self.var_map, WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)

	def __eq__(self, other: PolyType) -> bool:
		"""Verifies strict value equality between two canonical R[x] elements."""
		return (self is other) or (self.var_map == other.var_map and len(self.coeff_list) == len(other.coeff_list) and all(p1 == p2 and c1 == c2 for (c1, p1), (c2, p2) in zip(self.coeff_list, other.coeff_list)))

	def __divmod__(self, other: PolyType) -> tuple[PolyType, PolyType]:
		"""
		The primary calculation engine for simultaneous quotient and remainder extraction over R[x].
		Why: Evaluates both targets in a single streaming pass to minimize algebraic 
		allocation overhead and prevent redundant AST traversals.
		"""
		if not self:
			return self, self
		elif self is other:
			return self._gen_one_node_(), self._gen_zero_node_()
		elif other.is_one():
			return self, self._gen_zero_node_()
		verify(self.base_d == other.base_d, AlgebraError.DOMAIN_CONFLICT, self, other)
		q, r, vmap = PolyMath.StreamingDivision(aquire_trait(self.base_d), self.coeff_list, other.coeff_list, self.var_map, other.var_map, False)
		res_q, res_r = PolyType(self.base_d, q, vmap, WrapperFlags.UNSORTED), PolyType(self.base_d, r, vmap, WrapperFlags.UNSORTED)
		if RuntimeConfig.DEBUG_CRITICAL:
			# Verify the arithmetic division axiom
			verify(res_q * other + res_r == self, AlgebraError.RING_COMPUTE_FAILED, q, r)
		return res_q, res_r

	def __bool__(self) -> bool:
		"""Evaluates to False if the element represents the logical R[x] zero additive identity."""
		return len(self.coeff_list) > 1 or bool(self.coeff_list[0][1]) or bool(self.coeff_list[0][0])

	# --- Special Ring Element ---

	def is_one(self) -> bool:
		"""Returns True iff the polynomial is the constant multiplicative identity 1."""
		return len(self.coeff_list) == 1 and not self.coeff_list[0][1] and self.coeff_list[0][0].is_one()

	# --- Algebraic Reduction Support ---

	def is_unit(self) -> bool:
		"""Returns True iff the polynomial is a constant term whose coefficient is a unit in the base ring."""
		return len(self.coeff_list) == 1 and not self.coeff_list[0][1] and self.coeff_list[0][0].is_unit()

	def _get_div_struct_(self) -> div_struct:
		"""
		Provides the fractional decomposition blueprint for polynomials used as coefficients.
		Why: Enables nested multivariate polynomial reduction to extract common polynomial 
		content factors via PolyReduceMultiVar.
		"""
		def comb_num(num1, num2):
			res = reduce_result(ReductionType.CALC_MCD)
			Reduction.PolyReduceMultiVar(num1, num2, res)
			return res.mcd if not res.mcd.is_unit() else None
		def create_poly_type(num, den):
			from .RingUtils import wrap_up_with_container
			return wrap_up_with_container(num, DomainLevel.POLY, do_fallback=True)
		return div_struct(create_poly_type, comb_num, None, self.coeff_list[0][0].one(), None)

	def _get_num_den_(self) -> div_num_den:
		"""Exposes the polynomial itself as the integral numerator with no denominator."""
		return div_num_den(self, None)

	def sort_and_combine_terms(self) -> None:
		"""Sorts polynomial terms into canonical descending order and merges like-exponent terms."""
		if self.flags & WrapperFlags.UNSORTED:
			self.coeff_list = PolyMath.SortPolynomialTerms(self.coeff_list)
			PolyMath.CombineTerms(self.coeff_list)
			self.flags &= ~WrapperFlags.UNSORTED

	def align_var_map(self) -> None:
		"""Prunes unused variables with zero exponents across all terms and compacts exponent tuples."""
		if self.flags & WrapperFlags.UNALIGNED_FOR_VARMAP:
			erase_map = VarMgr.ReduceVarMap(self.coeff_list, self.var_map)
			map_len = len(erase_map)
			self.coeff_list = [[c, tuple([pow_tuple[i] for i in range(0, map_len) if erase_map[i]]) if pow_tuple else ()] for c, pow_tuple in self.coeff_list]
			self.var_map = [v for v, e in zip(self.var_map, erase_map) if e]
			self.flags &= ~WrapperFlags.UNALIGNED_FOR_VARMAP

	def normalize(self) -> None:
		"""Triggers an in-place canonical reduction cascading down to nested sub-components."""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.sort_and_combine_terms()
			self.align_var_map()
			if not (self.flags & (WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)):
				self.flags &= ~WrapperFlags.UNNORMALIZED

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the R[x] element up the algebraic coercion tower (e.g., toward higher-dimensional POLY or FRAC).
		Delegates routing and instantiation to TypeGraph to maintain decoupling.
		"""
		return TypeGraph.RoutePromote(DomainLevel.POLY, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses a constant polynomial (zero degree across all variables) down to its base coefficient kernel.
		Bypasses redundant allocations by unwrapping the underlying constant wrappernode directly.
		"""
		return TypeGraph.RouteFallback(DomainLevel.POLY, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.POLY, PolyType)
