"""
FILE: test_reduction_verified.py
DESCRIPTION:
Comprehensive verification suite for the updated Reduction module:
1. Zero-polynomial GCD reduction invariants: gcd(0, P) == P, gcd(0, 0) == 1.
2. Regression test for cv_index == -1 when comm_var is eliminated.
3. Tuple unpacking and power vector alignment verification.
4. Non-canonical fraction equality via cross-multiplication zero-testing.
"""

import unittest
from algebra.DomainLevel import DomainLevel
from algebra.TypeFactory import TypeFactory
from algebra.RingUtils import wrap_up_with_container
from algebra.Reduction import Reduction, reduce_result, ReductionType
from algebra.Utility import DebugLevel, SetDebugLevel

class TestReductionVerified(unittest.TestCase):
	"""Rigorous tests confirming mathematical stability of Reduction.py."""
	_debug_latched = False

	def setUp(self):
		"""Prepare base ring scalars."""
		if not TestReductionVerified._debug_latched:
			TestReductionVerified._debug_latched = True
			breakpoint()
		SetDebugLevel(DebugLevel.DEBUG_FULL)
		self.int_zero = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 0), DomainLevel.INT, do_fallback=True)
		self.int_one = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 1), DomainLevel.INT, do_fallback=True)
		self.int_two = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 2), DomainLevel.INT, do_fallback=True)
		self.int_three = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 3), DomainLevel.INT, do_fallback=True)
		self.int_five = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 5), DomainLevel.INT, do_fallback=True)

		self.rat_one = wrap_up_with_container(TypeFactory.create(DomainLevel.RAT, 1, 1), DomainLevel.RAT, do_fallback=True)
		self.rat_two = wrap_up_with_container(TypeFactory.create(DomainLevel.RAT, 2, 1), DomainLevel.RAT, do_fallback=True)

	def _wrap_poly(self, base_d: DomainLevel, terms: list, var_map: list):
		"""Helper to create wrapped PolyType nodes."""
		node = TypeFactory.create(DomainLevel.POLY, base_d, terms, var_map)
		return wrap_up_with_container(node, DomainLevel.POLY, do_fallback=True)

	# =========================================================================
	# 1. ZERO-ELEMENT & TRIVIAL BOUNDARY INVARIANTS
	# =========================================================================

	def test_gcd_with_zero_polynomial(self):
		"""
		[TEST-BOUNDARY-01] Mathematical axiom: gcd(0, P) == P.
		Zero polynomial MUST yield the other polynomial as the GCD.
		"""
		# P = 2*x + 1
		p = self._wrap_poly(DomainLevel.INT, [[self.int_two, (1,)], [self.int_one, ()]], ["x"])
		# Zero polynomial anchor: [0, ()]
		p_zero = self._wrap_poly(DomainLevel.INT, [[self.int_zero, ()]], [])

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceMultiVar(p_zero.promote_to_top_level(), p.promote_to_top_level(), res)

		gcd = res.mcd
		self.assertEqual(gcd.var_map, ["x"])
		self.assertEqual(len(gcd.coeff_list), 2)
		self.assertEqual(gcd.coeff_list[0][0].wrappernode.nval, 2)
		self.assertEqual(gcd.coeff_list[1][0].wrappernode.nval, 1)

	def test_gcd_of_two_zeros(self):
		"""
		[TEST-BOUNDARY-02] Mathematical boundary: gcd(0, 0) == 1 (or canonical unit).
		Prevents division-by-zero crashes in 0/0 fraction reduction pipelines.
		"""
		p_zero1 = self._wrap_poly(DomainLevel.INT, [[self.int_zero, ()]], [])
		p_zero2 = self._wrap_poly(DomainLevel.INT, [[self.int_zero, ()]], [])

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceMultiVar(p_zero1.promote_to_top_level(), p_zero2.promote_to_top_level(), res)

		gcd = res.mcd
		# Must resolve to a unit constant (1) to safeguard fraction normalization
		self.assertTrue(gcd.is_unit(), "gcd(0, 0) must resolve to unit to protect fractions.")

	# =========================================================================
	# 2. VARIABLE ELIMINATION & TUPLE TENSOR REGRESSION
	# =========================================================================

	def test_multivar_regression_comm_var_elimination(self):
		"""
		[TEST-REGRESSION-01] Validates DEFECT-01 and DEFECT-02 fixes:
		P1 = x*y^2 + 2*y^2 = y^2 * (x + 2)
		P2 = x*y + 2*y     = y * (x + 2)
		Common divisor is y*(x + 2).
		If we test:
		P1 = x*y + 2*y     = y * (x + 2)
		P2 = x*z + 2*z     = z * (x + 2)
		Variables: P1 in ['x', 'y'], P2 in ['x', 'z'].
		Intersect: ['x'].
		Main variable comm_var = 'x'.
		GCD in Q(y, z)[x] is (x + 2).
		Then content extraction across Q(y, z) resolves with no remaining variables.
		"""
		p1 = self._wrap_poly(DomainLevel.INT, [
			[self.int_one, (1, 1)],  # x*y
			[self.int_two, (0, 1)]   # 2*y
		], ["x", "y"])

		p2 = self._wrap_poly(DomainLevel.INT, [
			[self.int_one, (1, 1)],  # x*z
			[self.int_two, (0, 1)]   # 2*z
		], ["x", "z"])

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		gcd = res.mcd
		# Expected GCD: x + 2
		self.assertEqual(gcd.var_map, ["x"])
		self.assertEqual(len(gcd.coeff_list), 2)
		self.assertEqual(gcd.coeff_list[0][1], (1,))
		self.assertEqual(gcd.coeff_list[0][0].wrappernode.nval, 1)
		self.assertEqual(gcd.coeff_list[1][1], ())
		self.assertEqual(gcd.coeff_list[1][0].wrappernode.nval, 2)

	def test_multivar_flat_power_tuple_integrity(self):
		"""
		[TEST-REGRESSION-02] Validates DEFECT-03 fix:
		Ensures power tuples are completely flat integers without nested tuples ((p,), pp).
		P1 = (x^2*y + 1)*(x + 1) = x^3*y + x^2*y + x + 1
		P2 = (x^2*y + 1)*(y + 1) = x^2*y^2 + x^2*y + y + 1
		GCD must be strictly x^2*y + 1.
		"""
		p1_terms = [
			[self.int_one, (3, 1)],  # x^3*y
			[self.int_one, (2, 1)],  # x^2*y
			[self.int_one, (1, 0)],  # x
			[self.int_one, ()]       # 1
		]
		p2_terms = [
			[self.int_one, (2, 2)],  # x^2*y^2
			[self.int_one, (2, 1)],  # x^2*y
			[self.int_one, (0, 1)],  # y
			[self.int_one, ()]       # 1
		]

		p1 = self._wrap_poly(DomainLevel.INT, p1_terms, ["x", "y"])
		p2 = self._wrap_poly(DomainLevel.INT, p2_terms, ["x", "y"])

		res = reduce_result(ReductionType.CALC_MCD)
		Reduction.PolyReduceMultiVar(p1.wrappernode, p2.wrappernode, res)

		gcd = res.mcd
		self.assertEqual(gcd.var_map, ["x", "y"])
		self.assertEqual(len(gcd.coeff_list), 2)
		
		# Verify tuple flatness: strictly tuple of ints
		for _, p in gcd.coeff_list:
			self.assertTrue(all(isinstance(deg, int) for deg in p), 
							f"Corrupted power tuple detected with non-int elements: {p}")
		
		self.assertEqual(gcd.coeff_list[0][1], (2, 1))
		self.assertEqual(gcd.coeff_list[1][1], ())

	# =========================================================================
	# 3. WEAK NORMAL FORM & ZERO-TESTING EQUALITY
	# =========================================================================

	def test_cross_multiplication_zero_testing_equality(self):
		"""
		[TEST-DESIGN-01] Validates user's Point 4 architectural choice:
		Testing non-canonical fractions via difference zero-testing:
		F1 = (x + 1) / (y + 1)
		F2 = (-x - 1) / (-y - 1)
		Both are mathematically equal even if denominators are unit associates (differ by -1).
		"""
		p_num1 = self._wrap_poly(DomainLevel.INT, [[self.int_one, (1,)], [self.int_one, ()]], ["x"])
		p_den1 = self._wrap_poly(DomainLevel.INT, [[self.int_one, (1,)], [self.int_one, ()]], ["y"])

		p_num2 = -p_num1
		p_den2 = -p_den1

		# Direct cross-multiplication: num1 * den2 - den1 * num2 == 0
		diff = (p_num1 * p_den2) - (p_den1 * p_num2)
		self.assertFalse(bool(diff), "Cross multiplication difference must evaluate to zero.")


if __name__ == "__main__":
	breakpoint()
	SetDebugLevel(DebugLevel.DEBUG_FULL)
	unittest.main()