"""
FILE: test_reduction_stress.py
DESCRIPTION:
Exhaustive stress tests for the algebraic Reduction pipeline:
1. Integer extended GCD and Bézout coefficient extraction.
2. Single-variable GCD over Q[x] and Gauss's Lemma content extraction over Z[x].
3. Multi-variable GCD where the leading variable is eliminated (no_first_var path).
4. Deep multi-variable non-trivial common factor reduction.
"""

import unittest
from algebra.DomainLevel import DomainLevel
from algebra.TypeFactory import TypeFactory
from algebra.RingUtils import wrap_up_with_container
from algebra.Reduction import Reduction, reduce_result, ReductionType
from algebra.Utility import DebugLevel, SetDebugLevel

class TestReductionStress(unittest.TestCase):
	"""Stress suite validating algebraic invariants in Reduction.py."""
	_debug_latched = False

	def setUp(self):
		"""Prepare base ring scalars for INT and RAT."""
		if not TestReductionStress._debug_latched:
			TestReductionStress._debug_latched = True
			breakpoint()
		SetDebugLevel(DebugLevel.DEBUG_FULL)
		self.int_zero = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 0), DomainLevel.INT, do_fallback=True)
		self.int_one = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 1), DomainLevel.INT, do_fallback=True)
		self.int_two = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 2), DomainLevel.INT, do_fallback=True)
		self.int_three = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 3), DomainLevel.INT, do_fallback=True)
		self.int_four = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 4), DomainLevel.INT, do_fallback=True)
		self.int_five = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 5), DomainLevel.INT, do_fallback=True)
		self.int_six = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 6), DomainLevel.INT, do_fallback=True)
		self.int_seven = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 7), DomainLevel.INT, do_fallback=True)

		self.rat_one = wrap_up_with_container(TypeFactory.create(DomainLevel.RAT, 1, 1), DomainLevel.RAT, do_fallback=True)

	def _wrap_poly(self, base_d: DomainLevel, terms: list, var_map: list):
		"""Construct a PolyType node wrapped inside a Ring container."""
		node = TypeFactory.create(DomainLevel.POLY, base_d, terms, var_map)
		return wrap_up_with_container(node, DomainLevel.POLY, do_fallback=True)

	def test_integer_bezout_identity(self):
		"""
		[TEST-REDUCTION-01] Validates Bézout identity on integers:
		gcd(a, b) = s*a + t*b == 1 for coprime integers (e.g. 7 and 5).
		"""
		res = reduce_result(ReductionType.CALC_BEZUR_COEFF)
		Reduction.ExecuteIntReduction(7, 5, res)

		s = res.l_remfactor_coeff
		t = res.r_remfactor_coeff

		# Verify identity: s * 7 + t * 5 == 1
		self.assertEqual(s * 7 + t * 5, 1, f"Bézout identity failed: {s}*7 + {t}*5 != 1")

	def test_single_var_gauss_lemma_content_extraction(self):
		"""
		[TEST-REDUCTION-02] Verifies Gauss's Lemma content removal over Z[x]:
		P1 = (2*x + 1)*(3*x + 2) = 6*x^2 + 7*x + 2
		P2 = (2*x + 1)*(5*x + 3) = 10*x^2 + 11*x + 3
		GCD must strictly be 2*x + 1 with integer coefficients.
		"""
		terms1 = [
			[self.int_six, (2,)],
			[self.int_seven, (1,)],
			[self.int_two, ()]
		]
		terms2 = [
			[wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 10), DomainLevel.INT), (2,)],
			[wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 11), DomainLevel.INT), (1,)],
			[self.int_three, ()]
		]

		p1 = self._wrap_poly(DomainLevel.INT, terms1, ["x"])
		p2 = self._wrap_poly(DomainLevel.INT, terms2, ["x"])

		res = reduce_result(ReductionType.CALC_MCD | ReductionType.CALC_L_REM | ReductionType.CALC_R_REM)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		gcd = res.mcd
		self.assertEqual(gcd.var_map, ["x"])
		self.assertEqual(len(gcd.coeff_list), 2)
		# Expected: 2*x + 1
		self.assertEqual(gcd.coeff_list[0][1], (1,))
		self.assertEqual(gcd.coeff_list[0][0].wrappernode.nval, 2)
		self.assertEqual(gcd.coeff_list[1][1], ())
		self.assertEqual(gcd.coeff_list[1][0].wrappernode.nval, 1)

		# Confirm exact quotient factor reconstruction
		l_rem = res.l_remfactor_coeff
		r_rem = res.r_remfactor_coeff
		self.assertEqual(l_rem * gcd, p1.wrappernode)
		self.assertEqual(r_rem * gcd, p2.wrappernode)

	def test_multivar_no_first_var_elimination(self):
		"""
		[TEST-REDUCTION-03] Triggers DEFECT-01 / DEFECT-02 regression path:
		P1 = x*y + y^2 = y*(x + y)
		P2 = x*y + 2*y = y*(x + 2)
		Variables: ['x', 'y']. Intersect: ['x', 'y']. Leading comm_var = 'x'.
		The GCD is y (degree in x is 0, triggering no_first_var = True).
		"""
		terms1 = [
			[self.int_one, (1, 1)],  # x*y
			[self.int_one, (0, 2)]   # y^2
		]
		terms2 = [
			[self.int_one, (1, 1)],  # x*y
			[self.int_two, (0, 1)]   # 2*y
		]

		p1 = self._wrap_poly(DomainLevel.INT, terms1, ["x", "y"])
		p2 = self._wrap_poly(DomainLevel.INT, terms2, ["x", "y"])

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		gcd = res.mcd
		# Expected GCD is y -> [(0, 1)] in ['x', 'y'] or [(1,)] in ['y']
		self.assertIn("y", gcd.var_map)
		self.assertEqual(len(gcd.coeff_list), 1)
		y_idx = gcd.var_map.index("y")
		self.assertEqual(gcd.coeff_list[0][1][y_idx], 1)
		self.assertEqual(gcd.coeff_list[0][0].wrappernode.nval, 1)

	def test_multivar_deep_common_factor(self):
		"""
		[TEST-REDUCTION-04] Full multivariate polynomial reduction:
		Factor: C = x*y + 1
		P1 = C * (x + 2) = x^2*y + 2*x*y + x + 2
		P2 = C * (y + 3) = x*y^2 + 3*x*y + y + 3
		"""
		p1_terms = [
			[self.int_one, (2, 1)],  # x^2*y
			[self.int_two, (1, 1)],  # 2*x*y
			[self.int_one, (1, 0)],  # x
			[self.int_two, ()]       # 2
		]
		p2_terms = [
			[self.int_one, (1, 2)],  # x*y^2
			[self.int_three, (1, 1)],# 3*x*y
			[self.int_one, (0, 1)],  # y
			[self.int_three, ()]     # 3
		]

		p1 = self._wrap_poly(DomainLevel.INT, p1_terms, ["x", "y"])
		p2 = self._wrap_poly(DomainLevel.INT, p2_terms, ["x", "y"])

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		gcd = res.mcd
		self.assertEqual(gcd.var_map, ["x", "y"])
		self.assertEqual(len(gcd.coeff_list), 2)
		# Monomial order: x*y should be first [(1, 1)], then 1 [()]
		self.assertEqual(gcd.coeff_list[0][1], (1, 1))
		self.assertEqual(gcd.coeff_list[0][0].wrappernode.nval, 1)
		self.assertEqual(gcd.coeff_list[1][1], ())
		self.assertEqual(gcd.coeff_list[1][0].wrappernode.nval, 1)


if __name__ == "__main__":
	breakpoint()
	SetDebugLevel(DebugLevel.DEBUG_FULL)
	unittest.main()