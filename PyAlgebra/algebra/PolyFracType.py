# =========================================================
# FILE: PolyFracType.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, RuntimeConfig, DebugLevel
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import DivisionCompWrapper
from .RingType import div_struct, div_num_den
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .TraitFlags import TraitFlags
from .BaseList import BaseList
from .PolyEngine import *
from .PolyMath import *
from .Reduction import *
from .TypeFactory import TypeFactory
from .TypeGraph import TypeGraph

class PolyFracInitStructure:
	"""
	Transient initialization descriptor pairing factor lists for numerator and denominator
	with scheduled index pairs for targeted pairwise GCD cancellation prior to expansion.
	Why: Prevents intermediate polynomial degree swell by cancelling common factors early.
	"""
	def __init__(self, num_list: list[CompRing], den_list: list[CompRing], reduce_idx_pair_list: list[tuple[int, int]]):
		self.num_list = num_list
		self.den_list = den_list
		self.reduce_idx_pair_list = reduce_idx_pair_list

class PolyFracType(DivisionCompWrapper):
	"""
	Concrete representation of a Field of Rational Functions (R(x)) at Level 5 (FRAC).
	Why: Manages a division ring over a composite topology. Enforces strict structural 
	isomorphism between the numerator and denominator DAGs.
	"""
	def __init__(self, base_d: DomainLevel, num: CompRing, den: CompRing, reduce_pairs: PolyFracInitStructure = None):
		super().__init__()
		verify(base_d == DomainLevel.POLY)
		self.domain = DomainLevel.FRAC
		self.base_d = base_d
		def _verify_div_component_(comp, base_d, trait_flags, none_zero: bool, str_info: str):
			# Enforces strict topological isomorphism across the rational function components
			verify(comp.domain == DomainLevel.POLY, AlgebraError.DOMAIN_NOT_ALIGNED, str_info, comp)
			verify(comp.base_d == base_d, AlgebraError.DOMAIN_NOT_ALIGNED, str_info, comp)
			verify(comp.trait_flags == trait_flags, AlgebraError.TRAIT_NOT_ALIGNED, str_info, comp)
			verify(comp.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.COMPOSITE), AlgebraError.TRAIT_NOT_ALIGNED, str_info, comp)
			if none_zero:
				verify(bool(comp), AlgebraError.DIVIDE_BY_ZERO, str_info, comp)
		self.num = num
		self.den = den
		if reduce_pairs is None:
			base_d = num.base_d
			trait_flags = num.trait_flags
			_verify_div_component_(num, base_d, trait_flags, False, "[NUM]: ")
			_verify_div_component_(den, base_d, trait_flags, True, "[DEN]: ")
		else:
			verify(reduce_pairs.num_list and reduce_pairs.den_list, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, reduce_pairs.num_list, reduce_pairs.den_list)
			base_d = reduce_pairs.num_list[0].base_d
			trait_flags = reduce_pairs.num_list[0].trait_flags
			i = 0
			for N in reduce_pairs.num_list:
				_verify_div_component_(N, base_d, trait_flags, False, f"[NUM{i}]: ")
				i += 1
			i = 0
			for D in reduce_pairs.den_list:
				_verify_div_component_(D, base_d, trait_flags, True, f"[DEN{i}]: ")
				i += 1
			for pn, pd in reduce_pairs.reduce_idx_pair_list:
				verify(pn>=0 and pn<len(reduce_pairs.num_list), AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, pn)
				verify(pd>=0 and pd<len(reduce_pairs.den_list), AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, pd)
		self.reduce_pairs = reduce_pairs
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK | WrapperFlags.UNALIGNED_FOR_VARMAP)
		self.normalize() # this creates uniformed var_map for PolyFracType
		if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			VerifyAlgebraTree(self)

	def __repr__(self) -> str:
		"""Returns the canonical string formatting of R(x)."""
		return f"~F({self.num!r}, {self.den!r})"

	def __iter__(self):
		"""Yields internal numerator and denominator sub-nodes for DAG traversal."""
		class ItemTag:
			def __init__(self, power, tag):
				self.power = power
				self.tag = tag
		yield self.num, ItemTag(None, 1)
		yield self.den, ItemTag(None, 2)

	def _gen_zero_node_(self):
		"""Generates a canonical zero rational function node sharing the same base domain."""
		return PolyFracType(self.base_d, None, None, PolyFracInitStructure([self.num.zero()], [self.den.one()], []))

	def _gen_one_node_(self):
		"""Generates a canonical unity rational function node sharing the same base domain."""
		return PolyFracType(self.base_d, None, None, PolyFracInitStructure([self.num.one()], [self.den.one()], []))

	def __add__(self, other: PolyFracType) -> PolyFracType:
		"""Implements rational function addition with scheduled cross-denominator GCD reductions."""
		if not self:
			return other
		elif not other:
			return self
		return PolyFracType(self.base_d, None, None, PolyFracInitStructure([self.num*other.den+self.den*other.num], [self.den, other.den], [[0,0], [0,1]]))

	def __sub__(self, other: PolyFracType) -> PolyFracType:
		"""Implements rational function subtraction with scheduled cross-denominator GCD reductions."""
		if not other:
			return self
		elif not self:
			return -other
		elif self is other:
			return self._gen_zero_node_()
		return PolyFracType(self.base_d, None, None, PolyFracInitStructure([self.num*other.den-self.den*other.num], [self.den, other.den], [[0,0], [0,1]]))

	def __mul__(self, other: PolyFracType) -> PolyFracType:
		"""Implements rational function multiplication with cross-pair GCD cancellation."""
		if not self:
			return self
		elif not other:
			return other
		elif self.is_one():
			return other
		elif other.is_one():
			return self
		return PolyFracType(self.base_d, None, None, PolyFracInitStructure([self.num, other.num], [self.den, other.den], [[0,1], [1,0]]))

	def __neg__(self) -> PolyFracType:
		"""Computes the unique additive inverse element of R(x)."""
		if not self:
			return self
		return PolyFracType(self.base_d, None, None, PolyFracInitStructure([-self.num], [self.den], []))

	def __eq__(self, other: PolyFracType) -> bool:
		"""Verifies structural and semantic value equality across canonical R(x) elements."""
		return (self is other) or self.num*other.den == self.den*other.num

	def __truediv__(self, other: PolyFracType) -> PolyFracType:
		"""
		Executes exact rational function division (A/B) / (C/D) = (A*D) / (B*C),
		scheduling cross-pair GCD reductions (A with C, D with B) prior to multiplication.
		"""
		if not self:
			return self
		elif self is other:
			return self._gen_one_node_()
		elif other.is_one():
			return self
		return PolyFracType(self.base_d, None, None, PolyFracInitStructure([self.num, other.den], [self.den, other.num], [[0,1], [1,0]]))

	def __bool__(self) -> bool:
		"""Evaluates to False iff the numerator represents the mathematical zero polynomial."""
		return bool(self.num)

	# --- Special Ring Element ---

	def is_one(self) -> bool:
		"""Returns True iff both numerator and denominator are equal to unity."""
		return self.num.is_one() and self.den.is_one()

	# --- Algebraic Reduction Support ---

	def is_unit(self) -> bool:
		"""Returns True iff the fraction reduces to a unit in the underlying polynomial ring."""
		return self.num.is_unit() and self.den.is_one()

	def _get_div_struct_(self) -> div_struct:
		"""
		Provides the fractional decomposition blueprint for rational functions used as coefficients.
		Why: Enables nested multivariate polynomial reduction to extract common numerator/denominator 
		polynomial factors across coefficient towers.
		"""
		def comb_part(part1, part2):
			res = reduce_result(ReductionType.CALC_MCD)
			Reduction.PolyReduceMultiVar(part1, part2, res)
			return res.mcd if not res.mcd.is_unit() else None
		def create_polyfrac_type(num, den):
			from .RingUtils import wrap_up_with_container
			verify(num.domain == DomainLevel.POLY and den.domain == DomainLevel.POLY and num.base_d == den.base_d, AlgebraError.DOMAIN_NOT_ALIGNED, num, den)
			num = wrap_up_with_container(num, DomainLevel.POLY, do_fallback=True)
			den = wrap_up_with_container(den, DomainLevel.POLY, do_fallback=True)
			return wrap_up_with_container(PolyFracType(num.domain, num, den), DomainLevel.FRAC, do_fallback=True)
		part_one = TypeFactory.create(DomainLevel.POLY, self.num.base_d, [[self.num.promote_to_top_level().coeff_list[0][0].one(), ()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)
		return div_struct(create_polyfrac_type, comb_part, comb_part, part_one, part_one)

	def _get_num_den_(self) -> div_num_den:
		"""Exposes the promoted polynomial numerator and denominator kernels of this rational function."""
		return div_num_den(self.num.promote_to_top_level(), self.den.promote_to_top_level())

	def fake_create_var_map(self):
		"""Assigns an empty placeholder var_map; actual variable topologies live in num and den."""
		if self.flags & WrapperFlags.UNALIGNED_FOR_VARMAP:
			self.var_map = []
			self.flags &= ~WrapperFlags.UNALIGNED_FOR_VARMAP

	def final_adjust_den(self):
		"""Normalizes the denominator sign or divides out non-composite field denominators."""
		if (self.den.wrappernode.trait_flags & TraitFlags.DIVISION) and not (self.den.wrappernode.trait_flags & TraitFlags.COMPOSITE):
			q, r = self.num.__divmod__(self.den)
			verify(not bool(r), AlgebraError.BAD_REDUCTION, r)
			self.num = q
			self.den = self.den.one()
		elif self.den.wrappernode.domain == DomainLevel.INT and self.den.wrappernode.nval < 0:
			multiplier = -self.den.one()
			self.num *= multiplier
			self.den *= multiplier

	def normalize(self) -> None:
		"""Reduces numerator/denominator pairs to coprime canonical form and eliminates zero numerators."""
		from .RingUtils import wrap_up_with_container
		def _reduce_pair_(r1: CompRing, r2: CompRing) -> List[CompRing]:
			if r1 is r2:
				return r1.one(), r2.one()
			elif r2.is_unit() or r1.is_unit():
				return r1, r2
			res = reduce_result(ReductionType.CALC_L_REM | ReductionType.CALC_R_REM)
			Reduction.PolyReduceMultiVar(r1.promote_to_top_level(), r2.promote_to_top_level(), res)
			return wrap_up_with_container(res.l_remfactor_coeff, DomainLevel.POLY, do_fallback=True), wrap_up_with_container(res.r_remfactor_coeff, DomainLevel.POLY, do_fallback=True)
		if self.flags & WrapperFlags.UNNORMALIZED:
			num_is_zero = False
			if self.reduce_pairs is None:
				if not self.num:
					num_is_zero = True
					self.den = self.den.one()
				else:
					self.num, self.den = _reduce_pair_(self.num, self.den)
			else:
				if not all(self.reduce_pairs.num_list):
					num_is_zero = True
					self.num = self.reduce_pairs.num_list[0].zero()
					self.den = self.reduce_pairs.den_list[0].one()
				else:
					for pn, pd in self.reduce_pairs.reduce_idx_pair_list:
						self.reduce_pairs.num_list[pn], self.reduce_pairs.den_list[pd] = _reduce_pair_(self.reduce_pairs.num_list[pn], self.reduce_pairs.den_list[pd])
					self.num, self.den = None, None
					for _n in self.reduce_pairs.num_list:
						self.num = _n if self.num is None else self.num * _n
					for _d in self.reduce_pairs.den_list:
						self.den = _d if self.den is None else self.den * _d
			del self.reduce_pairs
			if not num_is_zero:
				self.final_adjust_den()
			self.fake_create_var_map()
			if not (self.flags & WrapperFlags.UNALIGNED_FOR_VARMAP):
				self.flags &= ~WrapperFlags.UNNORMALIZED

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the R(x) element up the algebraic coercion tower (e.g., embedding into a higher POLY or FRAC tier).
		Delegates routing and instantiation to TypeGraph to maintain decoupling.
		"""
		return TypeGraph.RoutePromote(DomainLevel.FRAC, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the rational function down to a pure polynomial (POLY) when the denominator reduces to unity.
		Bypasses allocations by returning the underlying numerator wrappernode directly.
		"""
		return TypeGraph.RouteFallback(DomainLevel.FRAC, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.FRAC, PolyFracType)
