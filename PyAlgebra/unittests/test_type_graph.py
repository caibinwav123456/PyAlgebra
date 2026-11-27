# =========================================================
# FILE: test_typegraph.py
# =========================================================
import pytest
from algebra.DomainLevel import DomainLevel
from algebra.TypeGraph import TypeGraph, bootstrap_type_graph
from algebra.AlgebraError import AlgebraVerifyFail

class TestTypeGraph:
	"""
	Strict single-threaded boundary tests for the TypeGraph routing matrix.
	Ensures O(1) lookups are safe and DAG directional invariants are maintained.
	"""

	def setup_method(self):
		"""Prepares the TypeGraph before each test."""
		TypeGraph._initialized = False
		bootstrap_type_graph()

	def test_matrix_initialization_bounds(self):
		"""
		Why: Verifies that the 2D Adjacency Matrix is correctly sized to prevent 
		IndexError (Array Out-of-Bounds) during O(1) lookups.
		"""
		size = DomainLevel.FRAC.value + 1
		assert len(TypeGraph._promote_matrix) == size
		assert len(TypeGraph._promote_matrix[0]) == size

	def test_directional_invariant_breach(self):
		"""
		Why: Enforces the Directed Acyclic Graph (DAG) property. 
		Promotions must strictly go UP the tower; fallbacks must strictly go DOWN.
		Attempting to register a reverse route must trigger a fatal verification failure.
		"""
		def dummy_func(node, cache): return node, cache

		# Act & Assert: Try to promote DOWN (Invalid)
		with pytest.raises(AlgebraVerifyFail):
			TypeGraph.register_promote_route(DomainLevel.RAT, DomainLevel.INT, dummy_func)

		# Act & Assert: Try to fallback UP (Invalid)
		with pytest.raises(AlgebraVerifyFail):
			TypeGraph.register_fallback_route(DomainLevel.INT, DomainLevel.RAT, dummy_func)

	def test_o1_route_resolution(self):
		"""
		Why: Verifies that the extracted metadata correctly resolves to the expected 
		coercion functions without traversing a while-loop chain.
		"""
		# Act
		route = TypeGraph.get_promote_route(DomainLevel.INT, DomainLevel.RAT)
		
		# Assert
		assert route is not None, "Fatal: Expected INT -> RAT route to be registered."
		assert callable(route), "Fatal: Route must be a callable function."