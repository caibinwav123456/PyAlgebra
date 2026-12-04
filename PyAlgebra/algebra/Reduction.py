# ==============================================================================
# FILE: Reduction.py (Algebraic Operation Engine - Fully Standardized)
# ==============================================================================

from __future__ import annotations
from typing import Tuple, Callable
from .AlgebraError import AlgebraError
from .Utility import verify, DebugLevel, RuntimeConfig
from .PolyMath import PolyMath, VarMgr
from .Ring import Ring
from .AlgebraicWrapper import AlgebraicWrapper
from .DomainLevel import *
from .TraitFlags import TraitFlags
from .WrapperFlags import WrapperFlags
from .MCD import mcd
from .TypeFactory import TypeFactory
from .RingUtils import wrap_up_with_container
from .BaseList import BaseList
from enum import IntEnum, auto
from .FlagsEnum import FlagsEnum

class ReductionTarget(IntEnum):
	ZERO_REMAINDER = auto()
	UNIT_REMAINDER = auto()

class ReductionType(FlagsEnum):
	CALC_MCD = auto()
	CALC_LCM = auto()
	CALC_L_REM = auto()
	CALC_R_REM = auto()
	CALC_BEZUR_COEFF = auto()

class reduce_result:
	def __init__(self, flags: ReductionType = 0):
		self.flags = flags
		self.l_remfactor_coeff = None
		self.r_remfactor_coeff = None
		self.mcd = None
		self.lcm = None

class Reduction:
	"""
	Algebraic GCD, LCM, and Bezout coefficient reduction engine for integers,
	univariate polynomials, and multivariate polynomials over Euclidean/Division base rings.
	"""
	class Reductor:
		def __init__(self, r: AlgebraicWrapper, target: ReductionTarget, _zero = None, _one = None, ok: bool = False):
			verify(target == ReductionTarget.ZERO_REMAINDER or target == ReductionTarget.UNIT_REMAINDER, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, target)
			verify(r.trait_flags & (TraitFlags.EUCLIDEAN | TraitFlags.COMPOSITE) \
				== (TraitFlags.EUCLIDEAN | TraitFlags.COMPOSITE), AlgebraError.TRAIT_NOT_ALIGNED, r)
			verify(r.domain == DomainLevel.POLY, AlgebraError.DOMAIN_NOT_ALIGNED, r)
			verify(len(r.coeff_list) > 0, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, r)
			base_ring = r.coeff_list[0][0]
			self.poly = r
			self.target = target
			self._zero = TypeFactory.create(DomainLevel.POLY, base_ring.domain, [[base_ring.zero(),()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP) if _zero is None else _zero
			self._one = TypeFactory.create(DomainLevel.POLY, base_ring.domain, [[base_ring.one(),()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP) if _one is None else _one
			self.acc = self._one
			self.cacc = self._zero
			self.ok = ok
			self.anchor = False

		def __divmod__(self, other: Reduction.Reductor) -> Tuple[Reduction.Reductor, Reduction.Reductor]:
			verify(self.target == other.target, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, self.target, other.target)
			verify(len(self.poly.coeff_list) > 0 and len(other.poly.coeff_list) > 0, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED, self, other)
			other.ok = (len(other.poly.coeff_list) == 1 and not other.poly.coeff_list[0][1])
			self.ok = other.ok
			if self.ok:
				if self.target == ReductionTarget.ZERO_REMAINDER:
					self_constant = (len(self.poly.coeff_list) == 1 and not self.poly.coeff_list[0][1])
					other.poly = self.poly if not self_constant and not bool(other.poly) else self._one
					self.poly = self._zero
				else: # self.target == ReductionTarget.UNIT_REMAINDER
					if (not self.anchor) and (not other.anchor):
						if bool(other.poly):
							other.anchor = True
						else:
							self.anchor = True
				return None, self
			pow1 = self.poly.coeff_list[0][1]
			pow2 = other.poly.coeff_list[0][1]
			pow1_maxorder = pow1[0] if pow1 else 0
			pow2_maxorder = pow2[0] if pow2 else 0
			if pow1_maxorder >= pow2_maxorder:
				q, r = self.poly.__divmod__(other.poly)
			else:
				q, r = self._zero, self.poly
			self.poly = r
			if self.target == ReductionTarget.UNIT_REMAINDER:
				self.acc -= other.cacc*q
				self.cacc -= other.acc*q
				self.anchor = True
				other.anchor = False
			return Reduction.Reductor(q, self.target, self._zero, self._one, self.ok), self

		def __floordiv__(self, other: Reduction.Reductor) -> Reduction.Reductor:
			"""Extracts the quotient by explicitly invoking the core __divmod__ contract."""
			quotient, _ = self.__divmod__(other)
			return quotient

		def __mod__(self, other: Reduction.Reductor) -> Reduction.Reductor:
			"""Extracts the remainder by explicitly invoking the core __divmod__ contract."""
			_, remainder = self.__divmod__(other)
			return remainder

	class IntReductor:
		def __init__(self, n: int, target: ReductionTarget, ok: bool = False):
			verify(target == ReductionTarget.ZERO_REMAINDER or target == ReductionTarget.UNIT_REMAINDER, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, target)
			verify(type(n) is int, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, n)
			self.n = n
			self.target = target
			self.acc = 1
			self.cacc = 0
			self.ok = ok
			self.anchor = False

		def __divmod__(self, other: Reduction.IntReductor) -> Tuple[Reduction.IntReductor, Reduction.IntReductor]:
			verify(self.target == other.target, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, self.target, other.target)
			other.ok = (other.n == 0 or abs(other.n) == 1)
			self.ok = other.ok
			if self.ok:
				if self.target == ReductionTarget.ZERO_REMAINDER:
					other.n = self.n if other.n == 0 else 1
					self.n = 0
				else: # self.target == ReductionTarget.UNIT_REMAINDER
					if (not self.anchor) and (not other.anchor):
						if other.n != 0:
							other.anchor = True
						else:
							self.anchor = True
				return None, self
			q, r = divmod(self.n, other.n)
			self.n = r
			if self.target == ReductionTarget.UNIT_REMAINDER:
				self.acc -= other.cacc*q
				self.cacc -= other.acc*q
				self.anchor = True
				other.anchor = False
			return Reduction.IntReductor(q, self.target, self.ok), self

		def __floordiv__(self, other: Reduction.IntReductor) -> Reduction.IntReductor:
			"""Extracts the quotient by explicitly invoking the core __divmod__ contract."""
			quotient, _ = self.__divmod__(other)
			return quotient

		def __mod__(self, other: Reduction.IntReductor) -> Reduction.IntReductor:
			"""Extracts the remainder by explicitly invoking the core __divmod__ contract."""
			_, remainder = self.__divmod__(other)
			return remainder

	@staticmethod
	def _handle_mcd_result_(r1, r2, m, result: reduce_result):
		if RuntimeConfig.DEBUG_CRITICAL:
			rem1 = r1 % m
			rem2 = r2 % m
			verify(not bool(rem1), AlgebraError.BAD_REDUCTION, rem1)
			verify(not bool(rem2), AlgebraError.BAD_REDUCTION, rem2)
		result.mcd = m
		if result.flags & ReductionType.CALC_L_REM:
			result.l_remfactor_coeff, l = r1.__divmod__(m)
			verify(not bool(l), AlgebraError.BAD_REDUCTION, l)
		if result.flags & ReductionType.CALC_R_REM:
			result.r_remfactor_coeff, r = r2.__divmod__(m)
			verify(not bool(r), AlgebraError.BAD_REDUCTION, r)
		if result.flags & ReductionType.CALC_LCM:
			if result.l_remfactor_coeff is not None:
				result.lcm = result.l_remfactor_coeff * r2
			elif result.r_remfactor_coeff is not None:
				result.lcm = result.r_remfactor_coeff * r1
			else:
				q, r = (r1*r2).__divmod__(result.mcd)
				verify(not bool(r), AlgebraError.BAD_REDUCTION, q, r)
				result.lcm = q

	@staticmethod
	def _handle_zero_mcd_result_(r1, r2, result: reduce_result) -> bool:
		"""
		Short-circuits GCD/LCM reduction when at least one operand is zero,
		strictly enforcing gcd(0, 0) == 0 and gcd(0, P) == P.
		"""
		if result.flags & ReductionType.CALC_BEZUR_COEFF:
			return False
		if r1 and r2:
			return False
		is_int = type(r1) is int
		verify((not is_int or type(r2) is int) and (is_int or type(r2) is not int), AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, r1, r2)
		r1_is_zero, r2_is_zero = not bool(r1), not bool(r2)
		result.mcd = r1 if r2_is_zero else r2
		if result.flags & ReductionType.CALC_LCM:
			result.lcm = r1 if r1_is_zero else r2 # = 0
		if ((result.flags & ReductionType.CALC_L_REM) and not r1_is_zero) or ((result.flags & ReductionType.CALC_R_REM) and not r2_is_zero):
			if is_int:
				_one = 1
			else:
				base_ring = r1.coeff_list[0][0]
				_one = TypeFactory.create(DomainLevel.POLY, base_ring.domain, [[base_ring.one(),()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)
		if result.flags & ReductionType.CALC_L_REM:
			result.l_remfactor_coeff = r1 if r1_is_zero else _one
		if result.flags & ReductionType.CALC_R_REM:
			result.r_remfactor_coeff = r2 if r2_is_zero else _one
		return True

	@staticmethod
	def _handle_post_reduction_(target: ReductionTarget, b1, b2, r1, r2, m, result: reduce_result, gen_bezur_coeff: Callable):
		if target == ReductionTarget.UNIT_REMAINDER:
			verify((b1.anchor or b2.anchor) and not (b1.anchor and b2.anchor), AlgebraError.BAD_REDUCTION, b1, b2)
			anchor = b1 if b1.anchor else b2
			acc1 = b1.acc if b1.anchor else b2.cacc
			acc2 = b1.cacc if b1.anchor else b2.acc
			result.l_remfactor_coeff, result.r_remfactor_coeff = gen_bezur_coeff(anchor, acc1, acc2)
		else:
			Reduction._handle_mcd_result_(r1, r2, m, result)

	@staticmethod
	def ExecutePolyReduction(r1: AlgebraicWrapper, r2: AlgebraicWrapper, result: reduce_result):
		if Reduction._handle_zero_mcd_result_(r1, r2, result):
			return
		verify(r1.domain == DomainLevel.POLY and r2.domain == DomainLevel.POLY, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)
		target = ReductionTarget.UNIT_REMAINDER if result.flags & ReductionType.CALC_BEZUR_COEFF else ReductionTarget.ZERO_REMAINDER
		b1 = Reduction.Reductor(r1, target)
		b2 = Reduction.Reductor(r2, target, b1._zero, b1._one)
		m = mcd(b1, b2).poly
		def gen_bezur_coeff(anchor, acc1, acc2):
			anchor_constant = (len(anchor.poly.coeff_list) == 1 and not anchor.poly.coeff_list[0][1])
			verify(anchor_constant and bool(anchor.poly), AlgebraError.BAD_REDUCTION, anchor.poly)
			q1, r1 = acc1.__divmod__(anchor.poly)
			q2, r2 = acc2.__divmod__(anchor.poly)
			verify(not bool(r1) and not bool(r2), AlgebraError.BAD_REDUCTION, r1, r2)
			return q1, q2
		Reduction._handle_post_reduction_(target, b1, b2, r1, r2, m, result, gen_bezur_coeff)

	@staticmethod
	def ExecuteIntReduction(n1: int, n2: int, result: reduce_result):
		if Reduction._handle_zero_mcd_result_(n1, n2, result):
			return
		verify(type(n1) is int and type(n2) is int, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, n1, n2)
		target = ReductionTarget.UNIT_REMAINDER if result.flags & ReductionType.CALC_BEZUR_COEFF else ReductionTarget.ZERO_REMAINDER
		b1 = Reduction.IntReductor(n1, target)
		b2 = Reduction.IntReductor(n2, target)
		m = mcd(b1, b2).n
		def gen_bezur_coeff(anchor, acc1, acc2):
			verify(abs(anchor.n) == 1, AlgebraError.BAD_REDUCTION, anchor.n)
			q1 = acc1 * anchor.n
			q2 = acc2 * anchor.n
			return q1, q2
		Reduction._handle_post_reduction_(target, b1, b2, n1, n2, m, result, gen_bezur_coeff)

	@staticmethod
	def _extract_coeff_factors_(r: AlgebraicWrapper, interface, merge_num, merge_den, num_stopped, den_stopped, default_merge_num_func, default_merge_den_func, force_override_default = False):
		for item, _ in r:
			if num_stopped and den_stopped:
				break

			if interface is None:
				interface = item._get_div_struct_()
				if interface is None:
					break

				if interface.cb_num_comb is None or force_override_default:
					interface.cb_num_comb = default_merge_num_func
				if interface.cb_den_comb is None or force_override_default:
					interface.cb_den_comb = default_merge_den_func

			num_den = item._get_num_den_()
			if num_den is None:
				continue

			if not num_stopped:
				if merge_num is None:
					merge_num = num_den.num
				elif num_den.num is not None:
					merge_num = interface.cb_num_comb(merge_num, num_den.num)
					if merge_num is None:
						num_stopped = True

			if not den_stopped:
				if merge_den is None:
					merge_den = num_den.den
				elif num_den.den is not None:
					merge_den = interface.cb_den_comb(merge_den, num_den.den)
					if merge_den is None:
						den_stopped = True

		return interface, merge_num, merge_den, num_stopped, den_stopped

	@staticmethod
	def _reduce_poly_coeffs_(node_list: List[AlgebraicWrapper], default_merge_num_func, default_merge_den_func, force_override_default: bool = False):
		interface, merge_num, merge_den = None, None, None
		num_stopped, den_stopped = False, False
		for r in node_list:
			interface, merge_num, merge_den, num_stopped, den_stopped = Reduction._extract_coeff_factors_(r, interface, merge_num, merge_den, num_stopped, den_stopped, default_merge_num_func, default_merge_den_func, force_override_default)
		if interface is not None and interface.cb_gen_ring is not None and not (num_stopped and den_stopped):
			r_final = interface.cb_gen_ring(merge_num if merge_num is not None else interface.ref_one_num, \
				merge_den if merge_den is not None else interface.ref_one_den)
			is_div_ring = r_final.trait_flags & TraitFlags.DIVISION
			return r_final, [TypeFactory.create(r.domain, r.base_d, [[item/r_final if is_div_ring else item//r_final, tag.power] for item, tag in r], r.var_map) for r in node_list]
		else:
			return None, node_list

	@staticmethod
	def PolyReduceSingleVar(r1: AlgebraicWrapper, r2:AlgebraicWrapper, result: reduce_result, is_down_multi_var: bool = False):
		"""
		Computes GCD/LCM and cofactor quotients for univariate polynomials over a division base ring
		by extracting content factors and running Euclidean reduction on primitive parts.
		"""
		verify(not (result.flags & ReductionType.CALC_BEZUR_COEFF), AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, r1, r2)
		verify(r1.domain == DomainLevel.POLY and r2.domain == DomainLevel.POLY, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)
		verify(r1.base_d == r2.base_d, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)
		verify(r1.trait_flags == r2.trait_flags and (r1.trait_flags & TraitFlags.COMPOSITE), AlgebraError.TRAIT_NOT_ALIGNED, r1, r2)
		verify(len(r1.var_map) <= 1 and len(r2.var_map) <= 1, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, r1.var_map, r2.var_map)

		base_d = r1.base_d
		verify(get_trait_with_domain(base_d, TraitFlags.DIVISION), AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, base_d)

		if Reduction._handle_zero_mcd_result_(r1, r2, result):
			return

		def _default_merge_coeff_(a, b):
			m = mcd(a, b)
			bunit = (abs(m) == 1 if type(m) is int else m.is_unit())
			return None if bunit else m

		def _mcd_merge_coeff_(a, b):
			res = reduce_result(ReductionType.CALC_MCD)
			Reduction.PolyReduceMultiVar(a, b, res)
			m = res.mcd
			return None if len(m.coeff_list) == 1 and not m.coeff_list[0][1] else m

		def _lcm_merge_coeff_(a, b):
			res = reduce_result(ReductionType.CALC_LCM)
			Reduction.PolyReduceMultiVar(a, b, res)
			return res.lcm

		comm_factor, [rr1, rr2] = Reduction._reduce_poly_coeffs_([r1, r2], _default_merge_coeff_, _default_merge_coeff_)
		comm_factor = TypeFactory.create(DomainLevel.POLY, base_d, [[comm_factor, ()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP) if comm_factor is not None else None

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.ExecutePolyReduction(rr1, rr2, res)
		prime_factor = res.mcd
		del rr1, rr2

		if not prime_factor.is_unit():
			if is_down_multi_var:
				_, [prime_factor] = Reduction._reduce_poly_coeffs_([prime_factor], _mcd_merge_coeff_, _lcm_merge_coeff_, True)
			else:
				_, [prime_factor] = Reduction._reduce_poly_coeffs_([prime_factor], _default_merge_coeff_, _default_merge_coeff_)
			comm_final = comm_factor * prime_factor if comm_factor is not None else prime_factor
		else:
			comm_final = comm_factor
		if comm_final is None:
			comm_final = TypeFactory.create(DomainLevel.POLY, base_d, [[prime_factor.coeff_list[0][0].one(),()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)
		del comm_factor, prime_factor

		Reduction._handle_mcd_result_(r1, r2, comm_final, result)

	@staticmethod
	def PolyReduceSingleVarBaseInt(r1: AlgebraicWrapper, r2:AlgebraicWrapper) -> AlgebraicWrapper:
		"""
		Computes the GCD of two univariate polynomials over the integer ring Z[x]
		by temporarily embedding them into Q[x], invoking PolyReduceSingleVar,
		verifying integral closure, and demoting the result back to Z[x].
		"""
		verify(r1.base_d == DomainLevel.INT and r2.base_d == DomainLevel.INT, AlgebraError.DOMAIN_CONFLICT, r1, r2)
		clist1 = [[wrap_up_with_container(c.wrappernode, DomainLevel.RAT), p] for c, p in r1.coeff_list]
		clist2 = [[wrap_up_with_container(c.wrappernode, DomainLevel.RAT), p] for c, p in r2.coeff_list]
		poly1 = TypeFactory.create(DomainLevel.POLY, DomainLevel.RAT, clist1, r1.var_map)
		poly2 = TypeFactory.create(DomainLevel.POLY, DomainLevel.RAT, clist2, r2.var_map)

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceSingleVar(poly1, poly2, res)
		m = res.mcd

		verify(not any(c.wrappernode.domain>DomainLevel.INT for c, _ in m.coeff_list), AlgebraError.BAD_REDUCTION, m)
		comlist = [[wrap_up_with_container(c.wrappernode, DomainLevel.INT), p] for c, p in m.coeff_list]
		com_r = TypeFactory.create(DomainLevel.POLY, DomainLevel.INT, comlist, m.var_map)
		return com_r

	@staticmethod
	def PolyDemoteNonMainVars(r1: AlgebraicWrapper, r2:AlgebraicWrapper, base_d: DomainLevel, comm_var: str) -> Tuple[AlgebraicWrapper, AlgebraicWrapper]:
		"""
		Projects two multivariate polynomials onto the common main variable `comm_var`,
		demoting all remaining non-main variables into coefficient polynomials wrapped
		in the rational function field (FRAC) to enable univariate Euclidean reduction.
		"""
		def _insert_item_(imap, r, p, index):
			if p:
				new_pow = tuple(p[0:index] + p[index+1:]) if p else ()
				item = [p[index], [r, new_pow if any(new_pow) else ()]]
			else:
				item = [0, [r, ()]]
			if item[0] not in imap.keys():
				imap[item[0]] = [item[1]]
			else:
				imap[item[0]].append(item[1])

		r1_index = r1.var_map.index(comm_var)
		r2_index = r2.var_map.index(comm_var)
		varmap1_left = r1.var_map[0:r1_index]+r1.var_map[r1_index+1:]
		varmap2_left = r2.var_map[0:r2_index]+r2.var_map[r2_index+1:]

		co_map1, co_map2 = {}, {}
		for r, p in r1.coeff_list:
			_insert_item_(co_map1, r, p, r1_index)
		for r, p in r2.coeff_list:
			_insert_item_(co_map2, r, p, r2_index)

		main_c1, main_c2 = [], []
		for pp in sorted(co_map1.keys(), reverse=True):
			coeffs = co_map1[pp]
			poly_node = TypeFactory.create(DomainLevel.POLY, base_d, coeffs, varmap1_left, WrapperFlags.UNSORTED)
			poly_r = wrap_up_with_container(poly_node, DomainLevel.FRAC, base_d=DomainLevel.POLY, bases=BaseList(DomainLevel.POLY, base_d), do_fallback=True)
			main_c1.append([poly_r, (pp,) if pp>0 else ()])
		poly_r1 = TypeFactory.create(DomainLevel.POLY, DomainLevel.FRAC, main_c1, [comm_var], WrapperFlags.UNSORTED)
		for pp in sorted(co_map2.keys(), reverse=True):
			coeffs = co_map2[pp]
			poly_node = TypeFactory.create(DomainLevel.POLY, base_d, coeffs, varmap2_left, WrapperFlags.UNSORTED)
			poly_r = wrap_up_with_container(poly_node, DomainLevel.FRAC, base_d=DomainLevel.POLY, bases=BaseList(DomainLevel.POLY, base_d), do_fallback=True)
			main_c2.append([poly_r, (pp,) if pp>0 else ()])
		poly_r2 = TypeFactory.create(DomainLevel.POLY, DomainLevel.FRAC, main_c2, [comm_var], WrapperFlags.UNSORTED)
		# del main_c1, main_c2, co_map1, co_map2

		return poly_r1, poly_r2

	@staticmethod
	def PolyLiftLowerVars(m: AlgebraicWrapper, base_d: DomainLevel, comm_var: str) -> AlgebraicWrapper:
		"""
		Lifts a univariate polynomial over a rational function coefficient domain
		back into a flat, canonical multivariate polynomial over `base_d`,
		reconstructing the unified variable map and flattened exponent tuples.
		"""
		verify(not bool(m.var_map) or (len(m.var_map) == 1 and m.var_map[0] == comm_var), AlgebraError.BAD_REDUCTION, m.var_map)
		verify(m.base_d == DomainLevel.FRAC, AlgebraError.DOMAIN_CONFLICT, m)

		no_first_var = len(m.coeff_list) == 1 and not m.coeff_list[0][1]
		com_varmap = [var for c, _ in m.coeff_list for var in (c.bases.next.var_map if c.bases.next is not None else c.wrappernode.var_map)]
		final_varmap = sorted(set(com_varmap if no_first_var else [comm_var] + com_varmap))
		cv_index = final_varmap.index(comm_var) if comm_var in final_varmap else -1
		com_clist = []
		for c, p in m.coeff_list:
			verify(len(p)<=1, AlgebraError.BAD_REDUCTION, p)
			collapsed = c.bases.next is not None
			varmap = c.bases.next.var_map if collapsed else c.wrappernode.var_map
			if collapsed:
				# Automatically handle the case if no_first_var and cv_index == -1, generate tuple()
				pow_tuple = tuple([0 if i!=cv_index else p[0] for i in range(0, len(final_varmap))]) if p else ()
				ring = wrap_up_with_container(c.wrappernode, base_d, base_d=c.bases.next.base_d, bases=c.bases.next.next)
				com_clist.append([ring, pow_tuple])
			else:
				varmap = varmap if no_first_var else [comm_var] + varmap
				map_var = VarMgr.BuildTransientMap(varmap, final_varmap)
				for item, pp in c.wrappernode.coeff_list:
					pow_tuple = PolyMath._gen_remapped_pow_tuple_(pp if no_first_var else p+pp, map_var, len(final_varmap))
					if not any(pow_tuple):
						pow_tuple = ()
					com_clist.append([item, pow_tuple])
		com_clist = PolyMath.SortPolynomialTerms(com_clist, None, 0, False)
		comm_final = TypeFactory.create(DomainLevel.POLY, base_d, com_clist, final_varmap, WrapperFlags.UNSORTED)
		return comm_final

	@staticmethod
	def PolyReduceMultiVar(r1: AlgebraicWrapper, r2:AlgebraicWrapper, result: reduce_result):
		"""
		Computes GCD/LCM and cofactor quotients for multivariate polynomials by projecting
		onto a common main variable over a rational function field (FRAC) recursively.
		"""
		verify(not (result.flags & ReductionType.CALC_BEZUR_COEFF), AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, r1, r2)
		verify(r1.domain == DomainLevel.POLY and r2.domain == DomainLevel.POLY, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)
		verify(r1.base_d == r2.base_d, AlgebraError.DOMAIN_NOT_ALIGNED, r1, r2)
		verify(r1.trait_flags == r2.trait_flags and (r1.trait_flags & TraitFlags.COMPOSITE), AlgebraError.TRAIT_NOT_ALIGNED, r1, r2)
		base_d = r1.base_d

		if Reduction._handle_zero_mcd_result_(r1, r2, result):
			return

		if len(r1.var_map) <= 1 and len(r2.var_map) <= 1 and (not r1.var_map or not r2.var_map or r1.var_map[0] == r2.var_map[0]):
			if get_trait_with_domain(base_d, TraitFlags.DIVISION):
				Reduction.PolyReduceSingleVar(r1, r2, result)
				return
			elif base_d == DomainLevel.INT:
				com_r = Reduction.PolyReduceSingleVarBaseInt(r1, r2)
				Reduction._handle_mcd_result_(r1, r2, com_r, result)
				return

		comm_vars = VarMgr.IntersectMap(r1.var_map, r2.var_map)
		if not comm_vars:
			def _default_merge_coeff_(a, b):
				m = mcd(a, b)
				bunit = (abs(m) == 1 if type(m) is int else m.is_unit())
				return None if bunit else m

			comm_factor, [rr1, rr2] = Reduction._reduce_poly_coeffs_([r1, r2], _default_merge_coeff_, _default_merge_coeff_)
			if comm_factor is None:
				comm_final = TypeFactory.create(DomainLevel.POLY, base_d, [[r1.coeff_list[0][0].one(), ()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)
			else:
				comm_final = TypeFactory.create(DomainLevel.POLY, base_d, [[comm_factor, ()]], [], WrapperFlags.UNSORTED | WrapperFlags.UNALIGNED_FOR_VARMAP)

			Reduction._handle_mcd_result_(r1, r2, comm_final, result)
			return

		comm_var = comm_vars[0]
		poly_r1, poly_r2 = Reduction.PolyDemoteNonMainVars(r1, r2, base_d, comm_var)

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceSingleVar(poly_r1, poly_r2, res, True)
		m = res.mcd
		del poly_r1, poly_r2

		if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_REPORT:
			for c, _ in m.coeff_list:
				bases = c.bases
				verify(bases is not None and bases.domain == DomainLevel.POLY and bases.base_d == base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED, c)
				if bases.next is not None:
					verify(bases.next.domain == base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED, bases)
					varmap = bases.next.var_map
				else:
					verify(c.wrappernode.domain == DomainLevel.POLY and c.wrappernode.base_d == base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED, c)
					varmap = c.wrappernode.var_map
				verify(comm_var not in varmap and all(v in r1.var_map and v in r2.var_map for v in varmap), AlgebraError.BAD_REDUCTION, c, varmap)

		comm_final = Reduction.PolyLiftLowerVars(m, base_d, comm_var)

		Reduction._handle_mcd_result_(r1, r2, comm_final, result)
