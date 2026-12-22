# ==============================================================================
# FILE: test_type_graph.py
# ==============================================================================
# DESCRIPTION:
# Comprehensive boundary and routing verification suite for TypeGraph.
# Validates O(1) adjacency matrix initialization, uninitialized fault traps,
# scalar/NIL promotions, maximal collapse fallbacks, composite BaseList
# topological rerouting, and strict cache contract enforcement.
# ==============================================================================

import unittest
from algebra.DomainLevel import DomainLevel, MAX_DOMAIN_LEVEL
from algebra.TypeGraph import TypeGraph, bootstrap_type_graph, default_promote, default_fallback
from algebra.TypeFactory import TypeFactory
from algebra.AlgebraicWrapper import AlgebraicWrapper
from algebra.RingUtils import wrap_up_with_container
from algebra.SpecialCache import special_cache
from algebra.BaseList import BaseList
from algebra.AlgebraError import AlgebraError
from algebra.Utility import AlgebraVerifyFail, DebugLevel, SetDebugLevel


class TestTypeGraph(unittest.TestCase):
	"""
	Strict single-threaded boundary tests for the TypeGraph routing matrix.
	Ensures O(1) lookups are safe and coercion contracts are enforced.
	"""

	def setUp(self):
		"""Re-bootstraps the TypeGraph cleanly before each test."""
		TypeGraph._initialized = False
		bootstrap_type_graph()

	def tearDown(self):
		"""Guarantees TypeGraph is left initialized for subsequent test suites."""
		if not TypeGraph._initialized:
			bootstrap_type_graph()

	# ==========================================================================
	# 1. MATRIX INITIALIZATION & UNINITIALIZED FAULT TRAPS
	# ==========================================================================

	def test_matrix_initialization_bounds(self):
		"""Verifies 2D promote and 1D fallback matrices match DomainLevel bounds."""
		size = MAX_DOMAIN_LEVEL.value + 1
		self.assertEqual(len(TypeGraph._promote_matrix), size)
		for row in TypeGraph._promote_matrix:
			self.assertEqual(len(row), size)
		self.assertEqual(len(TypeGraph._fallback_matrix), size)

	def test_uninitialized_access_traps(self):
		"""Ensures accessing or registering routes before bootstrap raises deterministic errors."""
		TypeGraph._initialized = False

		with self.assertRaises(AlgebraVerifyFail) as ctx_reg_p:
			TypeGraph.register_promote_route(DomainLevel.INT, DomainLevel.RAT, default_promote)
		self.assertEqual(ctx_reg_p.exception.code, AlgebraError.TYPE_GRAPH_REG_FAILED)

		with self.assertRaises(AlgebraVerifyFail) as ctx_reg_f:
			TypeGraph.register_fallback_route(DomainLevel.INT, default_fallback)
		self.assertEqual(ctx_reg_f.exception.code, AlgebraError.TYPE_GRAPH_REG_FAILED)

		with self.assertRaises(AlgebraVerifyFail) as ctx_get_p:
			TypeGraph.get_promote_route(DomainLevel.INT, DomainLevel.RAT)
		self.assertEqual(ctx_get_p.exception.code, AlgebraError.TYPE_GRAPH_ROUTE_FAILED)

		with self.assertRaises(AlgebraVerifyFail) as ctx_get_f:
			TypeGraph.get_fallback_route(DomainLevel.INT)
		self.assertEqual(ctx_get_f.exception.code, AlgebraError.TYPE_GRAPH_ROUTE_FAILED)

	# ==========================================================================
	# 2. BASE SCALAR & NIL PROMOTION / FALLBACK ROUTES
	# ==========================================================================

	def test_nil_promotion_routes(self):
		"""Validates newly added NIL escalation paths to INT, RAT, and CPLX."""
		nil_node = TypeFactory.create(DomainLevel.NIL)

		p_int, _ = TypeGraph.RoutePromote(DomainLevel.NIL, DomainLevel.INT, nil_node, None)
		self.assertEqual(p_int.domain, DomainLevel.INT)
		self.assertEqual(p_int.nval, 0)

		p_rat, _ = TypeGraph.RoutePromote(DomainLevel.NIL, DomainLevel.RAT, nil_node, None)
		self.assertEqual(p_rat.domain, DomainLevel.INT)
		self.assertEqual(p_rat.nval, 0)

		p_cplx, _ = TypeGraph.RoutePromote(DomainLevel.NIL, DomainLevel.CPLX, nil_node, None)
		self.assertEqual(p_cplx.domain, DomainLevel.CPLX)
		self.assertFalse(bool(p_cplx))

	def test_scalar_promotions_and_fallbacks(self):
		"""Validates INT <-> RAT <-> CPLX O(1) routing edges."""
		# INT(5) -> RAT(5/1) -> INT(5)
		i5 = TypeFactory.create(DomainLevel.INT, 5)
		r5, _ = TypeGraph.RoutePromote(DomainLevel.INT, DomainLevel.RAT, i5, None)
		self.assertEqual(r5.domain, DomainLevel.RAT)
		self.assertEqual(r5.num, 5)
		self.assertEqual(r5.den, 1)

		i5_back, _ = TypeGraph.RouteFallback(DomainLevel.RAT, r5, None)
		self.assertEqual(i5_back.domain, DomainLevel.INT)
		self.assertEqual(i5_back.nval, 5)

		# INT(0) -> NIL
		i0 = TypeFactory.create(DomainLevel.INT, 0)
		nil_back, _ = TypeGraph.RouteFallback(DomainLevel.INT, i0, None)
		self.assertEqual(nil_back.domain, DomainLevel.NIL)

		# Non-zero INT(5) fallback stays INT and sets cache.ok = True
		cache = special_cache()
		i5_stay, cache = TypeGraph.RouteFallback(DomainLevel.INT, i5, cache)
		self.assertEqual(i5_stay.domain, DomainLevel.INT)
		self.assertTrue(cache.ok)

		# RAT(3/2) -> CPLX(3/2 + 0i) -> RAT(3/2)
		r32 = TypeFactory.create(DomainLevel.RAT, 3, 2)
		c32, _ = TypeGraph.RoutePromote(DomainLevel.RAT, DomainLevel.CPLX, r32, None)
		self.assertEqual(c32.domain, DomainLevel.CPLX)

		fb_cache = special_cache()
		r32_back, fb_cache = AlgebraicWrapper._dispatch_fallback_(c32, fb_cache)
		self.assertEqual(r32_back.domain, DomainLevel.RAT)
		self.assertEqual(r32_back.num, 3)
		self.assertEqual(r32_back.den, 2)
		self.assertTrue(fb_cache.ok)

	# ==========================================================================
	# 3. COMPOSITE PROMOTION, TOPOLOGICAL REROUTING & FALLBACK COLLAPSE
	# ==========================================================================

	def test_composite_promotion_and_topological_rerouting(self):
		"""Validates RoutePromote dynamic rerouting via BaseList chain."""
		from algebra.WrapperFlags import WrapperFlags
		i7 = TypeFactory.create(DomainLevel.INT, 7)
		i7.flags &= ~WrapperFlags.UNFALLBACK
		# Target is FRAC, but cache.bases points to POLY over INT['x']
		base_chain = BaseList(DomainLevel.POLY, DomainLevel.INT, ["x"], None)
		cache = special_cache(base_chain)

		poly_node, out_cache = TypeGraph.RoutePromote(DomainLevel.INT, DomainLevel.FRAC, i7, cache)
		self.assertTrue(out_cache.ok)
		self.assertEqual(poly_node.domain, DomainLevel.POLY)
		self.assertEqual(poly_node.base_d, DomainLevel.INT)
		self.assertEqual(poly_node.coeff_list[0][0].wrappernode.nval, 7)

	def test_composite_fallback_collapse(self):
		"""Validates POLY constant collapse and BaseList unwrapping."""
		i9 = wrap_up_with_container(TypeFactory.create(DomainLevel.INT, 9), DomainLevel.INT, do_fallback=True)
		poly_const = TypeFactory.create(DomainLevel.POLY, DomainLevel.INT, [[i9, ()]], ["x"])

		cache = special_cache()
		collapsed, out_cache = TypeGraph.RouteFallback(DomainLevel.POLY, poly_const, cache)
		self.assertTrue(out_cache.ok)
		self.assertEqual(collapsed.domain, DomainLevel.INT)
		self.assertEqual(collapsed.nval, 9)
		self.assertIsNotNone(out_cache.bases)
		self.assertEqual(out_cache.bases.domain, DomainLevel.INT)

	# ==========================================================================
	# 4. CONTRACT DECORATOR ENFORCEMENT (BAD_PROMOTION / BAD_DEMOTION)
	# ==========================================================================

	def test_contract_enforcement_traps(self):
		"""Ensures base/composite cache presence contracts cannot be violated."""
		i1 = TypeFactory.create(DomainLevel.INT, 1)

		# Base promotion must reject non-None cache
		with self.assertRaises(AlgebraVerifyFail) as ctx_base_p:
			TypeGraph.RoutePromote(DomainLevel.INT, DomainLevel.RAT, i1, special_cache())
		self.assertEqual(ctx_base_p.exception.code, AlgebraError.BAD_PROMOTION)

		# Composite promotion must reject None cache
		with self.assertRaises(AlgebraVerifyFail) as ctx_comp_p:
			TypeGraph.RoutePromote(DomainLevel.INT, DomainLevel.POLY, i1, None)
		self.assertEqual(ctx_comp_p.exception.code, AlgebraError.BAD_PROMOTION)

		# Composite fallback must reject None cache
		i1_ring = wrap_up_with_container(i1, DomainLevel.INT, do_fallback=True)
		poly = TypeFactory.create(DomainLevel.POLY, DomainLevel.INT, [[i1_ring, ()]], [])
		with self.assertRaises(AlgebraVerifyFail) as ctx_comp_f:
			TypeGraph.RouteFallback(DomainLevel.POLY, poly, None)
		self.assertEqual(ctx_comp_f.exception.code, AlgebraError.BAD_DEMOTION)

		# FRAC -> FRAC promotion without nested POLY base must fail verification
		one_poly = wrap_up_with_container(poly, DomainLevel.POLY, do_fallback=True)
		frac = TypeFactory.create(DomainLevel.FRAC, DomainLevel.POLY, one_poly, one_poly)
		bad_frac_cache = special_cache(BaseList(DomainLevel.FRAC, DomainLevel.INT, [], None))
		with self.assertRaises(AlgebraVerifyFail) as ctx_frac_p:
			TypeGraph.RoutePromote(DomainLevel.FRAC, DomainLevel.FRAC, frac, bad_frac_cache)
		self.assertEqual(ctx_frac_p.exception.code, AlgebraError.BAD_PROMOTION)


if __name__ == "__main__":
	unittest.main()
