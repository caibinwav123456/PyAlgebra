"""
FILE: test_wester_lewis_boundaries.py
DESCRIPTION:
Classic Wester & Lewis-Wester CAS boundary benchmark suite translated to the
Algebra CAS Kernel interfaces. Covers maximal collapse, Gaussian rationals Q(i),
disjoint-variable GCD content extraction, non-monic division, symbolic matrix
determinants over R(x, y), and strict error-contract boundaries.
"""

import unittest

from algebra.AlgebraError import AlgebraError
from algebra.DomainLevel import DomainLevel
from algebra.Reduction import Reduction, ReductionType, reduce_result
from algebra.RingUtils import wrap_up_with_container
from algebra.TypeFactory import TypeFactory
from algebra.Utility import AlgebraVerifyFail, DebugLevel, RuntimeConfig


class TestWesterLewisBoundaries(unittest.TestCase):
	"""Classic CAS boundary and correctness benchmark suite."""

	@classmethod
	def setUpClass(cls):
		from algebra.TypeGraph import TypeGraph, bootstrap_type_graph
		if not TypeGraph._initialized:
			bootstrap_type_graph()

	def _int(self, n: int):
		return wrap_up_with_container(TypeFactory.create(DomainLevel.INT, n), DomainLevel.INT, do_fallback=True)

	def _rat(self, n: int, d: int):
		return wrap_up_with_container(TypeFactory.create(DomainLevel.RAT, n, d), DomainLevel.RAT, do_fallback=True)

	def _cplx(self, re_n: int, re_d: int, im_n: int, im_d: int):
		re = self._rat(re_n, re_d)
		im = self._rat(im_n, im_d)
		return wrap_up_with_container(TypeFactory.create(DomainLevel.CPLX, re, im), DomainLevel.CPLX, do_fallback=True)

	def _poly(self, base_d: DomainLevel, terms: list, var_map: list):
		node = TypeFactory.create(DomainLevel.POLY, base_d, terms, var_map)
		return wrap_up_with_container(node, DomainLevel.POLY, do_fallback=True)

	def _frac(self, num, den):
		node = TypeFactory.create(DomainLevel.FRAC, DomainLevel.POLY, num, den)
		return wrap_up_with_container(node, DomainLevel.FRAC, do_fallback=True)

	# =========================================================================
	# 1. WESTER MAXIMAL COLLAPSE & GAUSSIAN RATIONALS Q(i)
	# =========================================================================

	def test_wester_maximal_collapse(self):
		"""[WESTER-01] Verifies maximal structural collapse across all tower levels."""
		# 6/3 -> Int(2)
		r = self._rat(6, 3)
		self.assertEqual(r._get_real_level_(), DomainLevel.INT)
		self.assertEqual(r.wrappernode, self._int(2).wrappernode)

		# (1 + i) * (1 - i) == 2 (collapses from CPLX down to INT)
		c1 = self._cplx(1, 1, 1, 1)
		c2 = self._cplx(1, 1, -1, 1)
		prod = c1 * c2
		self.assertEqual(prod._get_real_level_(), DomainLevel.INT)
		self.assertEqual(prod.wrappernode.nval, 2)

		# (x^2 - 1) / (x - 1) -> Poly(x + 1)
		one = self._int(1)
		neg_one = self._int(-1)
		num = self._poly(DomainLevel.INT, [[one, (2,)], [neg_one, ()]], ["x"])
		den = self._poly(DomainLevel.INT, [[one, (1,)], [neg_one, ()]], ["x"])
		frac = self._frac(num, den)
		expected = self._poly(DomainLevel.INT, [[one, (1,)], [one, ()]], ["x"])
		self.assertEqual(frac._get_real_level_(), DomainLevel.POLY)
		self.assertEqual(frac.wrappernode, expected.wrappernode)

	def test_wester_gaussian_rational_division(self):
		"""[WESTER-02] Verifies exact field division in Q(i): (3 + 4i) / (1 - 2i) == -1 + 2i."""
		a = self._cplx(3, 1, 4, 1)
		b = self._cplx(1, 1, -2, 1)
		expected = self._cplx(-1, 1, 2, 1)
		self.assertEqual(a / b, expected)

	# =========================================================================
	# 2. DISJOINT VARIABLES & NON-MONIC POLYNOMIAL DIVISION
	# =========================================================================

	def test_disjoint_var_gcd_content_extraction(self):
		"""[WESTER-03] Verifies gcd(2x + 2, 4z + 4) == 2 when variables are disjoint."""
		two = self._int(2)
		four = self._int(4)
		p1 = self._poly(DomainLevel.INT, [[two, (1,)], [two, ()]], ["x"])
		p2 = self._poly(DomainLevel.INT, [[four, (1,)], [four, ()]], ["z"])

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceMultiVar(p1.promote_to_top_level(), p2.promote_to_top_level(), res)
		self.assertEqual(res.mcd.coeff_list[0][0].wrappernode.nval, 2)
		self.assertEqual(res.mcd.var_map, [])

	def test_non_monic_division_int_vs_rat(self):
		"""[WESTER-04] Compares non-monic division (3x^2 + 2x + 1) / (2x + 1) over Z vs Q."""
		# Over Q: exact quotient (3/2)x + 1/4, remainder 3/4
		p_rat = self._poly(DomainLevel.RAT, [[self._rat(3, 1), (2,)], [self._rat(2, 1), (1,)], [self._rat(1, 1), ()]], ["x"])
		d_rat = self._poly(DomainLevel.RAT, [[self._rat(2, 1), (1,)], [self._rat(1, 1), ()]], ["x"])
		q_rat, r_rat = divmod(p_rat, d_rat)
		self.assertEqual(q_rat * d_rat + r_rat, p_rat)
		self.assertEqual(r_rat._get_real_level_(), DomainLevel.RAT)
		self.assertEqual(r_rat.wrappernode.num, 3)
		self.assertEqual(r_rat.wrappernode.den, 4)

		# Over Z: Euclidean coeff division still satisfies q * d + r == p
		p_int = self._poly(DomainLevel.INT, [[self._int(3), (2,)], [self._int(2), (1,)], [self._int(1), ()]], ["x"])
		d_int = self._poly(DomainLevel.INT, [[self._int(2), (1,)], [self._int(1), ()]], ["x"])
		q_int, r_int = divmod(p_int, d_int)
		self.assertEqual(q_int * d_int + r_int, p_int)

	# =========================================================================
	# 3. LEWIS-WESTER SYMBOLIC MATRIX DETERMINANT OVER Q(x, y)
	# =========================================================================

	def test_lewis_wester_symbolic_determinant(self):
		"""
		[LEWIS-WESTER-01] Computes 2x2 symbolic determinant over Q(x, y):
		det([[x/y, 1/(x+y)], [y/x, 1/(x-y)]]) == (x^2*(x+y) - y^2*(x-y)) / (x*y*(x-y)*(x+y)).
		"""
		one = self._int(1)
		neg_one = self._int(-1)
		x = self._poly(DomainLevel.INT, [[one, (1,)]], ["x"])
		y = self._poly(DomainLevel.INT, [[one, (1,)]], ["y"])
		x_plus_y = self._poly(DomainLevel.INT, [[one, (1, 0)], [one, (0, 1)]], ["x", "y"])
		x_minus_y = self._poly(DomainLevel.INT, [[one, (1, 0)], [neg_one, (0, 1)]], ["x", "y"])
		poly_one = self._poly(DomainLevel.INT, [[one, ()]], [])

		m00 = self._frac(x, y)
		m01 = self._frac(poly_one, x_plus_y)
		m10 = self._frac(y, x)
		m11 = self._frac(poly_one, x_minus_y)

		det = m00 * m11 - m01 * m10

		exp_num = x * x * x_plus_y - y * y * x_minus_y
		exp_den = x * y * x_minus_y * x_plus_y
		expected = self._frac(exp_num, exp_den)
		self.assertEqual(det, expected)

	# =========================================================================
	# 4. HARD CONTRACT & ERROR BOUNDARIES
	# =========================================================================

	def test_error_boundaries(self):
		"""[BOUNDARY-ERR] Verifies zero-division and unsorted var_map contracts."""
		zero = self._int(0)
		one = self._int(1)
		with self.assertRaises(AlgebraVerifyFail) as ctx:
			_ = self._rat(1, 0)
		self.assertEqual(ctx.exception.code, AlgebraError.DIVIDE_BY_ZERO)

		p_one = self._poly(DomainLevel.INT, [[one, ()]], [])
		p_zero = self._poly(DomainLevel.INT, [[zero, ()]], [])
		with self.assertRaises(AlgebraVerifyFail) as ctx2:
			_ = self._frac(p_one, p_zero)
		self.assertEqual(ctx2.exception.code, AlgebraError.DIVIDE_BY_ZERO)

		if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
			with self.assertRaises(AlgebraVerifyFail) as ctx3:
				_ = self._poly(DomainLevel.INT, [[one, (1, 1)]], ["y", "x"])
			self.assertEqual(ctx3.exception.code, AlgebraError.VAR_MAP_NOT_SORTED)

	def test_gaussian_rational_poly_gcd_and_div(self):
		"""
		[WESTER-05] Verifies polynomial arithmetic and GCD over Q(i)[x],
		exercising RatCplxType._get_div_struct_ and GaussianInt content extraction.
		"""
		c_one = self._cplx(1, 1, 0, 1)
		c_neg_one = self._cplx(-1, 1, 0, 1)
		c_i = self._cplx(0, 1, 1, 1)
		c_neg_i = self._cplx(0, 1, -1, 1)
		c_one_plus_i = self._cplx(1, 1, 1, 1)

		# Common factor: (x - i)
		g = self._poly(DomainLevel.CPLX, [[c_one, (1,)], [c_neg_i, ()]], ["x"])
		# Cofactors: (x + 1 + i) and (x - 1)
		h1 = self._poly(DomainLevel.CPLX, [[c_one, (1,)], [c_one_plus_i, ()]], ["x"])
		h2 = self._poly(DomainLevel.CPLX, [[c_one, (1,)], [c_neg_one, ()]], ["x"])

		f1 = g * h1
		f2 = g * h2

		# Verify Euclidean division over Q(i)[x]
		q, r = divmod(f1, g)
		self.assertFalse(bool(r))
		self.assertEqual(q, h1)

		# Verify GCD and cofactor extraction over Q(i)[x]
		res = reduce_result(ReductionType.CALC_MCD | ReductionType.CALC_L_REM | ReductionType.CALC_R_REM)
		pf1 = f1.promote_to_top_level()
		pf2 = f2.promote_to_top_level()
		Reduction.PolyReduceMultiVar(pf1, pf2, res)

		self.assertEqual(res.mcd * res.l_remfactor_coeff, pf1)
		self.assertEqual(res.mcd * res.r_remfactor_coeff, pf2)
		self.assertEqual(res.mcd.coeff_list[0][1], (1,))

	def test_nested_polyfrac_tower_and_subst_oper(self):
		"""
		[TOWER-FRAC-01] Builds a 4-tier tower: Z[y] -> Q(y) -> Q(y)[x] -> Q(y)(x).
		1. Triggers EuclideanCompRing._special_align_bases_ (last1 is not bases1)
		   and executes `subst_oper` via divmod on FRAC-collapsed EuclideanCompRings.
		2. Verifies full arithmetic and GCD cancellation on the outer PolyFracType.
		"""
		one = self._int(1)
		neg_one = self._int(-1)
		y = self._poly(DomainLevel.INT, [[one, (1,)]], ["y"])
		y_plus_1 = self._poly(DomainLevel.INT, [[one, (1,)], [one, ()]], ["y"])
		y_minus_1 = self._poly(DomainLevel.INT, [[one, (1,)], [neg_one, ()]], ["y"])

		# Tier 2 (Inner FRAC): Q(y) elements
		frac_a = self._frac(y_plus_1, y)     # (y + 1) / y
		frac_b = self._frac(y_minus_1, y)    # (y - 1) / y
		frac_one = self._frac(self._poly(DomainLevel.INT, [[one, ()]], []), self._poly(DomainLevel.INT, [[one, ()]], []))

		# Tier 3 (EuclideanCompRing over FRAC): constant in x -> falls back to FRAC inside POLY shell
		eucl_a = self._poly(DomainLevel.FRAC, [[frac_a, ()]], [])
		eucl_b = self._poly(DomainLevel.FRAC, [[frac_b, ()]], [])

		# Guaranteed hit for _special_align_bases_ (last1 is FRAC != bases1 which is POLY)
		q, r = divmod(eucl_a, eucl_b)
		self.assertFalse(bool(r))
		self.assertEqual(q.wrappernode, self._frac(y_plus_1, y_minus_1).wrappernode)

		# Tier 4 (Outer FRAC): Q(y)(x) = PolyFracType over PolyType(FRAC)
		# f1 = ((y+1)/y * x + 1) / (x + 1),  f2 = ((y-1)/y * x + 1) / (x - 1)
		p_num1 = self._poly(DomainLevel.FRAC, [[frac_a, (1,)], [frac_one, ()]], ["x"])
		p_den1 = self._poly(DomainLevel.FRAC, [[frac_one, (1,)], [frac_one, ()]], ["x"])
		p_num2 = self._poly(DomainLevel.FRAC, [[frac_b, (1,)], [frac_one, ()]], ["x"])
		p_den2 = self._poly(DomainLevel.FRAC, [[frac_one, (1,)], [self._frac(self._poly(DomainLevel.INT, [[neg_one, ()]], []), self._poly(DomainLevel.INT, [[one, ()]], [])), ()]], ["x"])

		outer_f1 = self._frac(p_num1, p_den1)
		outer_f2 = self._frac(p_num2, p_den2)

		# Verify (f1 / f2) * f2 == f1 on the 4-tier rational function field
		res = (outer_f1 / outer_f2) * outer_f2
		self.assertEqual(res, outer_f1)

if __name__ == "__main__":
	unittest.main()