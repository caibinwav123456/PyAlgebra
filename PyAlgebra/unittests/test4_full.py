"""
FILE: test_multivar_stress.py
DESCRIPTION:
High-dimensional stress and boundary test suite targeting deep execution paths:
1. 3-variable and 4-variable recursive GCD/LCM with nested coefficient content extraction.
2. Multivariate polynomial reduction over Gaussian Rationals Q(i)[x, y].
3. High-density polynomial multiplication exceeding the 256-term Cauchy sliding window gate.
4. Rational function (PolyFracType) cross-cancellation cascades and maximal collapse invariants.
"""

import unittest
from algebra.DomainLevel import DomainLevel
from algebra.TypeFactory import TypeFactory
from algebra.RingUtils import wrap_up_with_container
from algebra.WrapperFlags import WrapperFlags
from algebra.BaseList import BaseList
from algebra.Reduction import Reduction, reduce_result, ReductionType


class TestMultivarStress(unittest.TestCase):
	"""Deep stress suite validating high-dimensional algebra and boundary contracts."""

	def _int(self, n: int):
		return wrap_up_with_container(TypeFactory.create(DomainLevel.INT, n), DomainLevel.INT, do_fallback=True)

	def _rat(self, num: int, den: int = 1):
		return wrap_up_with_container(TypeFactory.create(DomainLevel.RAT, num, den), DomainLevel.RAT, do_fallback=True)

	def _cplx(self, re_num: int, re_den: int, im_num: int, im_den: int):
		re = self._rat(re_num, re_den)
		im = self._rat(im_num, im_den)
		node = TypeFactory.create(DomainLevel.CPLX, re, im)
		return wrap_up_with_container(node, DomainLevel.CPLX, do_fallback=True)

	def _poly(self, base_d: DomainLevel, terms: list, var_map: list, base_chain=None):
		node = TypeFactory.create(DomainLevel.POLY, base_d, terms, var_map)
		if base_chain is None:
			return wrap_up_with_container(node, DomainLevel.POLY, do_fallback=True)
		return wrap_up_with_container(node, DomainLevel.POLY, base_d=base_d, bases=base_chain, do_fallback=True)

	def _frac(self, num_ring, den_ring):
		node = TypeFactory.create(DomainLevel.FRAC, DomainLevel.POLY, num_ring, den_ring)
		return wrap_up_with_container(node, DomainLevel.FRAC, do_fallback=True)

	def setUp(self):
		"""预缓存常用整数、有理数及高斯有理数标量外壳，减少测试用例内的重复构建。"""
		self.int_zero = self._int(0)
		self.int_one = self._int(1)
		self.int_neg_one = self._int(-1)
		self.int_two = self._int(2)
		self.int_three = self._int(3)

		self.rat_one = self._rat(1)
		self.rat_neg_one = self._rat(-1)
		self.rat_two = self._rat(2)
		self.rat_neg_three = self._rat(-3)

		self.cplx_one = self._cplx(1, 1, 0, 1)
		self.cplx_i = self._cplx(0, 1, 1, 1)
		self.cplx_neg_2i = self._cplx(0, 1, -2, 1)

	# ------------------------------------------------------------------
	# 1. 三元与四元高维多元 GCD / LCM 递归降维测试
	# ------------------------------------------------------------------

	def test_3var_recursive_gcd_and_lcm_over_Q(self):
		"""
		[STRESS-MV-01] 3-variable polynomials in Q[x, y, z] forcing multi-level
		PolyDemoteNonMainVars -> _mcd_merge_coeff_ / _lcm_merge_coeff_ -> PolyLiftLowerVars.
		Common factor C = (x + y + z) * (y*z + 1)
		P1 = C * (x - z + 2)
		P2 = C * (2*x + y - 3)
		"""
		vmap = ["x", "y", "z"]
		# x + y + z
		f1 = self._poly(DomainLevel.RAT, [
			[self.rat_one, (1, 0, 0)],
			[self.rat_one, (0, 1, 0)],
			[self.rat_one, (0, 0, 1)],
		], vmap)
		# y*z + 1
		f2 = self._poly(DomainLevel.RAT, [
			[self.rat_one, (0, 1, 1)],
			[self.rat_one, ()],
		], vmap)
		# x - z + 2
		cof1 = self._poly(DomainLevel.RAT, [
			[self.rat_one, (1, 0, 0)],
			[self.rat_neg_one, (0, 0, 1)],
			[self.rat_two, ()],
		], vmap)
		# 2*x + y - 3
		cof2 = self._poly(DomainLevel.RAT, [
			[self.rat_two, (1, 0, 0)],
			[self.rat_one, (0, 1, 0)],
			[self.rat_neg_three, ()],
		], vmap)

		expected_gcd = f1 * f2
		p1 = expected_gcd * cof1
		p2 = expected_gcd * cof2

		res = reduce_result(ReductionType.CALC_MCD | ReductionType.CALC_LCM | ReductionType.CALC_L_REM | ReductionType.CALC_R_REM)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		# Verify GCD up to unit scalar multiple in Q
		self.assertEqual(res.mcd * res.l_remfactor_coeff, p1.wrappernode)
		self.assertEqual(res.mcd * res.r_remfactor_coeff, p2.wrappernode)
		self.assertEqual(len(res.mcd.coeff_list), len(expected_gcd.wrappernode.coeff_list))

		# Verify fundamental identity: gcd(P1, P2) * lcm(P1, P2) == P1 * P2
		self.assertEqual(res.mcd * res.lcm, p1.wrappernode * p2.wrappernode)

	def test_4var_sparse_nested_content_reduction(self):
		"""
		[STRESS-MV-02] 4-variable polynomials in Q[w, x, y, z] with non-trivial
		multivariate content in lower variables:
		Content G = (y + z)
		Primitive common factor H = (w*x + z^2)
		P1 = G * H * (w + 1)
		P2 = G * H * (x - y)
		"""
		vmap = ["w", "x", "y", "z"]
		g = self._poly(DomainLevel.RAT, [[self.rat_one, (0, 0, 1, 0)], [self.rat_one, (0, 0, 0, 1)]], vmap)
		h = self._poly(DomainLevel.RAT, [[self.rat_one, (1, 1, 0, 0)], [self.rat_one, (0, 0, 0, 2)]], vmap)
		c1 = self._poly(DomainLevel.RAT, [[self.rat_one, (1, 0, 0, 0)], [self.rat_one, ()]], vmap)
		c2 = self._poly(DomainLevel.RAT, [[self.rat_one, (0, 1, 0, 0)], [self.rat_neg_one, (0, 0, 1, 0)]], vmap)

		p1, p2 = g * h * c1, g * h * c2

		res = reduce_result(ReductionType.CALC_MCD | ReductionType.CALC_L_REM | ReductionType.CALC_R_REM)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		self.assertEqual(res.mcd * res.l_remfactor_coeff, p1.wrappernode)
		self.assertEqual(res.mcd * res.r_remfactor_coeff, p2.wrappernode)
		self.assertEqual(len(res.mcd.coeff_list), 4)

	# ------------------------------------------------------------------
	# 2. 高斯有理数域 Q(i)[x, y] 上的多元约化测试
	# ------------------------------------------------------------------

	def test_multivar_gcd_over_gaussian_rationals(self):
		"""
		[STRESS-MV-03] Multivariate reduction over Q(i)[x, y], exercising
		RatCplxType._get_div_struct_ and GaussianInt content normalization:
		Common factor C = (1 + i)*x + (2 - i)*y
		P1 = C * (x + i)
		P2 = C * (y - 2*i)
		"""
		vmap = ["x", "y"]
		c = self._poly(DomainLevel.CPLX, [
			[self._cplx(1, 1, 1, 1), (1, 0)],   # (1 + i)*x
			[self._cplx(2, 1, -1, 1), (0, 1)],  # (2 - i)*y
		], vmap)
		q1 = self._poly(DomainLevel.CPLX, [
			[self.cplx_one, (1, 0)],   # x
			[self.cplx_i,   ()],       # + i
		], vmap)
		q2 = self._poly(DomainLevel.CPLX, [
			[self.cplx_one,    (0, 1)],  # y
			[self.cplx_neg_2i, ()],      # - 2i
		], vmap)

		p1, p2 = c * q1, c * q2

		res = reduce_result(ReductionType.CALC_MCD | ReductionType.CALC_L_REM | ReductionType.CALC_R_REM)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		self.assertEqual(res.mcd * res.l_remfactor_coeff, p1.wrappernode)
		self.assertEqual(res.mcd * res.r_remfactor_coeff, p2.wrappernode)
		self.assertEqual(len(res.mcd.coeff_list), 2)

	# ------------------------------------------------------------------
	# 3. 高密度多项式乘法（突破 256 项柯西对角线滑动窗口阈值）
	# ------------------------------------------------------------------

	def test_dense_cauchy_sliding_window_multiplication(self):
		"""
		[STRESS-MV-04] Dense bivariate multiplication with 20x20 = 400 term products
		(> MAX_FLAT_MUL_ITER_ITEM_CNT = 256), validating Cauchy diagonal batching,
		intermediate CombineTerms truncation, and full algebraic cancellation to zero.
		"""
		# Build dense 18-term polynomials A(x, y) and B(x, y) -> 18 * 18 = 324 products > 256
		terms_a = [[self._int(i + j + 1), (i, j)] for i in range(6) for j in range(3)]
		terms_b = [[self._int((i + 1) * (j + 2)), (i, j)] for i in range(3) for j in range(6)]

		poly_a = self._poly(DomainLevel.INT, terms_a, ["x", "y"])
		poly_b = self._poly(DomainLevel.INT, terms_b, ["x", "y"])

		# Verify algebraic identity: (A + B) * (A - B) == A^2 - B^2
		lhs = (poly_a + poly_b) * (poly_a - poly_b)
		rhs = (poly_a * poly_a) - (poly_b * poly_b)
		self.assertEqual(lhs, rhs)

		# Verify complete annihilation leaves canonical NilType with UNFALLBACK stripped
		diff = lhs - rhs
		self.assertFalse(bool(diff))
		self.assertEqual(diff.wrappernode.domain, DomainLevel.NIL)
		self.assertEqual(diff.wrappernode.flags & WrapperFlags.UNFALLBACK, 0)

	# ------------------------------------------------------------------
	# 4. 有理函数 PolyFracType 交叉消去与最大坍缩不变量测试
	# ------------------------------------------------------------------

	def test_polyfrac_cross_cancellation_and_maximal_collapse(self):
		"""
		[STRESS-MV-05] Exercises PolyFracInitStructure pairwise cancellation across
		multiplication and division, verifying maximal collapse down to POLY/INT
		when all denominator factors cancel out.
		F1 = ((x + y) * (x - y)) / ((x + 2*y) * (x - 1))
		F2 = ((x + 2*y) * (x - 1)) / (x + y)
		F1 * F2 must collapse strictly to (x - y) in DomainLevel.POLY!
		"""
		vmap = ["x", "y"]
		x_plus_y = self._poly(DomainLevel.INT, [[self.int_one, (1, 0)], [self.int_one, (0, 1)]], vmap)
		x_minus_y = self._poly(DomainLevel.INT, [[self.int_one, (1, 0)], [self.int_neg_one, (0, 1)]],vmap)
		x_plus_2y = self._poly(DomainLevel.INT, [[self.int_one, (1, 0)], [self.int_two, (0, 1)]], vmap)
		x_minus_1 = self._poly(DomainLevel.INT, [[self.int_one, (1, 0)], [self.int_neg_one, ()]], vmap)

		f1 = self._frac(x_plus_y * x_minus_y, x_plus_2y * x_minus_1)
		f2 = self._frac(x_plus_2y * x_minus_1, x_plus_y)

		prod = f1 * f2

		# Maximal Collapse Invariant: denominator reduces to 1, so wrappernode must collapse to POLY
		self.assertEqual(prod.wrappernode.domain, DomainLevel.POLY)
		self.assertEqual(prod.wrappernode.flags & WrapperFlags.UNFALLBACK, 0)
		self.assertEqual(prod.wrappernode, x_minus_y.wrappernode)

		# Dividing by itself must collapse all the way down to IntType(1) with UNFALLBACK cleared
		unity = prod / prod
		self.assertEqual(unity.wrappernode.domain, DomainLevel.INT)
		self.assertEqual(unity.wrappernode.nval, 1)
		self.assertEqual(unity.wrappernode.flags & WrapperFlags.UNFALLBACK, 0)


if __name__ == "__main__":
	unittest.main()
