# =========================================================
# FILE: TypeGraph.py
# =========================================================
from typing import Callable, Optional, List, Tuple
from .AlgebraError import AlgebraError
from .Utility import verify, WarningLevel, TRACE_LOG, DebugLevel, RuntimeConfig
from .DomainLevel import DomainLevel, MAX_DOMAIN_LEVEL
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperFlags import WrapperFlags
from .RingUtils import wrap_up_with_container
from .SpecialCache import special_cache
from .BaseList import BaseList
from .TraitFlags import TraitFlags

# ---------------------------------------------------------
# Type Definitions for Coercion Signatures
# ---------------------------------------------------------
# PromoteFunc: Executes structural escalation. Requires target domain and topological cache.
PromoteFunc = Callable[['AlgebraicWrapper', DomainLevel, special_cache], Tuple['AlgebraicWrapper', special_cache]]
# FallbackFunc: Executes structural collapse. Target domain is dynamically resolved via internal mathematical state.
FallbackFunc = Callable[['AlgebraicWrapper', special_cache], Tuple['AlgebraicWrapper', special_cache]]

def default_promote(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
	"""Default NOP (No-Operation) routing stub for unmapped promotion edges."""
	if cache is not None:
		cache.ok = True
	return node, cache

def default_fallback(node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
	"""Default NOP (No-Operation) routing stub for unmapped fallback edges."""
	if cache is not None:
		cache.ok = True
	return node, cache

class TypeGraph:
	"""
	High-performance Directed Acyclic Graph (DAG) orchestrating algebraic type coercions.

	Implements a deterministic finite state machine via an O(1) Adjacency Matrix.
	Why: This architecture completely bypasses polymorphic vtable overhead and deep 
	recursive call stacks, providing a flat, data-driven routing topology that is 
	highly optimized for future C++ compile-time resolution (constexpr arrays).
	"""

	# 2D Adjacency Matrix: [SourceDomain][TargetDomain] -> PromoteFunc
	_promote_matrix: List[List[Optional[PromoteFunc]]] = []
	# 1D Adjacency Array: [SourceDomain] -> FallbackFunc (Target is dynamically resolved)
	_fallback_matrix: List[Optional[FallbackFunc]] = []

	_initialized: bool = False

	@classmethod
	def initialize(cls) -> None:
		"""
		Bootstraps the adjacency matrices with safe NOP stubs.
		Must be invoked strictly once during system startup to prevent race conditions.
		"""
		if cls._initialized:
			return

		size = MAX_DOMAIN_LEVEL.value + 1
		cls._promote_matrix = [[default_promote for _ in range(size)] for _ in range(size)]
		cls._fallback_matrix = [default_fallback for _ in range(size)]
		cls._initialized = True

	@classmethod
	def register_promote_route(cls, src: DomainLevel, dst: DomainLevel, func: PromoteFunc) -> None:
		"""
		Injects a directed edge into the promotion DAG.

		@param src: The origin DomainLevel.
		@param dst: The target DomainLevel.
		@param func: The coercion functor executing the structural escalation.
		"""
		verify(cls._initialized, AlgebraError.TYPE_GRAPH_REG_FAILED)
		cls._promote_matrix[src.value][dst.value] = func

	@classmethod
	def register_fallback_route(cls, src: DomainLevel, func: FallbackFunc) -> None:
		"""
		Injects a directed edge into the fallback (demotion) DAG.

		@param src: The origin DomainLevel.
		@param func: The coercion functor executing the maximal structural collapse.
		"""
		verify(cls._initialized, AlgebraError.TYPE_GRAPH_REG_FAILED)
		cls._fallback_matrix[src.value] = func

	@classmethod
	def get_promote_route(cls, src: DomainLevel, dst: DomainLevel) -> Optional[PromoteFunc]:
		"""Executes an O(1) memory fetch to retrieve the exact promotion functor."""
		verify(cls._initialized, AlgebraError.TYPE_GRAPH_ROUTE_FAILED)
		return cls._promote_matrix[src][dst]

	@classmethod
	def get_fallback_route(cls, src: DomainLevel) -> Optional[FallbackFunc]:
		"""Executes an O(1) memory fetch to retrieve the exact fallback functor."""
		verify(cls._initialized, AlgebraError.TYPE_GRAPH_ROUTE_FAILED)
		return cls._fallback_matrix[src]

	@classmethod
	def RoutePromote(cls, src_d: DomainLevel, target_d: DomainLevel, node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		"""
		Primary dispatch gateway for upward type coercion.
		Why: Intercepts composite topological caches to dynamically reroute the target domain 
		based on the nested BaseList hierarchy, ensuring multi-variable alignment.
		"""
		# Topological Rerouting: Overrides the target domain with the nested base domain
		return cls.get_promote_route(src_d, cache.bases.domain if cache is not None and cache.bases is not None else target_d)(node, target_d, cache)

	@classmethod
	def RouteFallback(cls, src_d: DomainLevel, node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		"""Primary dispatch gateway for downward type coercion (maximal collapse)."""
		return cls.get_fallback_route(src_d)(node, cache)

# =========================================================
# ROUTING METADATA EXTRACTION (Bootstrap Script)
# =========================================================
def bootstrap_type_graph():
	"""
	Extracts hardcoded promote/fallback logic and registers them as functional edges.
	Executes during module initialization to populate the static routing matrices.
	"""
	TypeGraph.initialize()
	from .TypeFactory import TypeFactory

	# --- Decorators for Contract Enforcement ---
	def wrap_as_base_type_promotion(func: PromoteFunc) -> PromoteFunc:
		"""Enforces that base types (INT, RAT, CPLX) do not receive topological caches during promotion."""
		def wrappedfunc(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
			verify(cache is None, AlgebraError.BAD_PROMOTION, node, cache)
			return func(node, d, cache)
		return wrappedfunc

	def wrap_as_base_type_fallback(func: FallbackFunc) -> FallbackFunc:
		return func

	def wrap_as_comp_type_promotion(func: PromoteFunc) -> PromoteFunc:
		"""Enforces that composite types (POLY, FRAC) strictly require topological caches during promotion."""
		def wrappedfunc(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
			verify(cache is not None, AlgebraError.BAD_PROMOTION, node, cache)
			return func(node, d, cache)
		return wrappedfunc

	def wrap_as_comp_type_fallback(func: FallbackFunc) -> FallbackFunc:
		"""Enforces cache presence during composite structural collapse."""
		def wrappedfunc(node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
			verify(cache is not None, AlgebraError.BAD_DEMOTION, node, cache)
			return func(node, cache)
		return wrappedfunc

	_CANONICAL_RAT_ZERO = wrap_up_with_container(TypeFactory.create(DomainLevel.NIL), DomainLevel.RAT)

	# --- 1. Extract INT Routes ---
	def nil_to_int(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		return TypeFactory.create(DomainLevel.INT, 0), cache

	def int_to_rat(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		return TypeFactory.create(DomainLevel.RAT, node.nval, 1), cache

	def int_to_nil(node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		if node.nval == 0:
			return TypeFactory.create(DomainLevel.NIL), cache
		if cache is not None:
			cache.ok = True
		return node, cache

	# --- 2. Extract RAT Routes ---
	def x_to_cplx(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		re = wrap_up_with_container(node, DomainLevel.RAT)
		return TypeFactory.create(DomainLevel.CPLX, re, _CANONICAL_RAT_ZERO), cache

	def rat_to_int(node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		"""Collapses a canonical rational fraction p/1 down to an exact IntType(p) kernel."""
		if node.den == 1:
			return TypeFactory.create(DomainLevel.INT, node.num), cache
		if cache is not None:
			cache.ok = True
		return node, cache

	# --- 3. Extract CPLX Routes ---
	def cplx_to_rat(node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses a Gaussian rational (a + 0i) down to its underlying real wrappernode.
		Invariant: Because `node.re` already satisfies the maximal-collapse contract, returning 
		`node.re.wrappernode` directly yields the lowest possible domain (RAT, INT, or NIL) in O(1) time.
		"""
		if not node.im:
			return node.re.wrappernode, cache
		if cache is not None:
			cache.ok = True
		return node, cache

	# Registering Base Edges
	TypeGraph.register_promote_route(DomainLevel.NIL, DomainLevel.INT, wrap_as_base_type_promotion(nil_to_int))
	TypeGraph.register_promote_route(DomainLevel.NIL, DomainLevel.RAT, wrap_as_base_type_promotion(nil_to_int))
	TypeGraph.register_promote_route(DomainLevel.NIL, DomainLevel.CPLX, wrap_as_base_type_promotion(x_to_cplx))
	TypeGraph.register_promote_route(DomainLevel.INT, DomainLevel.RAT, wrap_as_base_type_promotion(int_to_rat))
	TypeGraph.register_promote_route(DomainLevel.INT, DomainLevel.CPLX, wrap_as_base_type_promotion(x_to_cplx))
	TypeGraph.register_promote_route(DomainLevel.RAT, DomainLevel.CPLX, wrap_as_base_type_promotion(x_to_cplx))

	TypeGraph.register_fallback_route(DomainLevel.INT, wrap_as_base_type_fallback(int_to_nil))
	TypeGraph.register_fallback_route(DomainLevel.RAT, wrap_as_base_type_fallback(rat_to_int))
	TypeGraph.register_fallback_route(DomainLevel.CPLX, wrap_as_base_type_fallback(cplx_to_rat))

	# --- 4. Extract Composite Routes (POLY / FRAC) ---
	def x_to_poly(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
		bases = cache.bases
		domain = bases.domain
		base_d = bases.base_d

		poly = wrap_up_with_container(node=node, d=base_d, base_d=bases.next.base_d if bases.next is not None else 0, bases=bases.next.next if bases.next is not None else None)
		newnode = TypeFactory.create(domain, base_d, [[poly, ()]], bases.next.var_map if bases.next is not None else [])
		cache.ok = True
		return newnode, cache

	def frac_promote_bias(node: AlgebraicWrapper, cache: special_cache):
		bases = cache.bases
		verify(bases is not None and bases.next is not None, AlgebraError.BAD_PROMOTION, node, cache)
		verify(bases.base_d == DomainLevel.POLY, AlgebraError.BAD_PROMOTION, node, cache)
		TRACE_LOG(WarningLevel.WARNING, "Attempting to escalate PolyFracType to PolyFracType. Verify upper bases alignment.")

	def poly_fallback_bias_phase0(node: AlgebraicWrapper, cache: special_cache):
		return len(node.coeff_list) == 1 and not node.coeff_list[0][1]

	def poly_fallback_bias_phase1(node: AlgebraicWrapper, cache: special_cache):
		return node.coeff_list[0][0]

	def frac_fallback_bias_phase0(node: AlgebraicWrapper, cache: special_cache):
		return node.den.is_one()

	def frac_fallback_bias_phase1(node: AlgebraicWrapper, cache: special_cache):
		item = node.den
		verify(node.base_d == item.domain, AlgebraError.BAD_DEMOTION, node, cache)
		return node.num

	def create_to_polyfractype_promote(metadata: List[Callable]) -> PromoteFunc:
		"""
		[C++ Migration Note - Closure Environment]
		Encapsulates the routing table context within an immutable closure environment.
		Why: This design strictly isolates the metadata, preventing global namespace pollution 
		and establishing a direct architectural mapping to C++ thread-local storage (TLS) 
		or stateless lambda captures (std::function with bound context).
		"""
		_meta = metadata

		def promote(node: AlgebraicWrapper, d: DomainLevel, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
			_meta[0](node, cache)
			bases = cache.bases
			domain = bases.domain
			base_d = bases.base_d

			num = wrap_up_with_container(node=node, d=base_d, base_d=bases.next.base_d if bases.next is not None else 0, bases=bases.next.next if bases.next is not None else None)
			"""
			# legacy codes
			full_base_chain, _ = CalcFullBaseChain(num.wrappernode, num.bases, novarmap = True)
			one = TypeFactory.create(DomainLevel.INT, 1)
			den = wrap_up_with_container(node=one, d=base_d, base_d=num.base_d, bases=full_base_chain)
			"""
			den = num.one()
			newnode = TypeFactory.create(domain, base_d, num, den)
			cache.ok = True
			return newnode, cache

		return promote

	def create_composite_type_fallback(metadata: List[Callable]) -> FallbackFunc:
		"""
		[C++ Migration Note - Closure Environment]
		Generates a stateful functor for composite fallback evaluation.
		Why: Decouples the specific structural evaluation logic (phase0/phase1) from the 
		generic topological unwrapping pipeline, adhering to the Strategy Pattern.
		"""
		_meta = metadata

		def fallback(node: AlgebraicWrapper, cache: special_cache) -> Tuple[AlgebraicWrapper, special_cache]:
			if _meta[0](node, cache):
				item = _meta[1](node, cache)
				verify(node.base_d == item.domain, AlgebraError.BAD_DEMOTION, node, cache)

				# Topological Unwrapping: Safely extracts the inner base list
				"""
				NOTE: Here we can modify the next attribute of BaseList to add to tail safely
				since this list is maintained sololy by the _dispatch_fallback_ method without any sharing
				"""
				verify(not (item.wrappernode.flags & WrapperFlags.UNFALLBACK), AlgebraError.BAD_DEMOTION, node, item)
				verify(cache.bases is None, AlgebraError.BAD_DEMOTION, node, item)
				bcom = item.trait_flags & TraitFlags.COMPOSITE
				cur_base = BaseList(item.domain, item.base_d if bcom else 0, node.var_map, item.bases if bcom else None)
				cache.bases = cur_base

				cache.ok = True
				if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
					from .PolyEngine import VerifyAlgebraTree
					VerifyAlgebraTree(item.wrappernode, cur_base)
				return item.wrappernode, cache

			cache.ok = True
			if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
				from .PolyEngine import VerifyAlgebraTree
				VerifyAlgebraTree(node, cache.bases)
			return node, cache

		return fallback

	# Registering Composite Edges
	TypeGraph.register_promote_route(DomainLevel.NIL, DomainLevel.POLY, wrap_as_comp_type_promotion(x_to_poly))
	TypeGraph.register_promote_route(DomainLevel.INT, DomainLevel.POLY, wrap_as_comp_type_promotion(x_to_poly))
	TypeGraph.register_promote_route(DomainLevel.RAT, DomainLevel.POLY, wrap_as_comp_type_promotion(x_to_poly))
	TypeGraph.register_promote_route(DomainLevel.CPLX, DomainLevel.POLY, wrap_as_comp_type_promotion(x_to_poly))
	TypeGraph.register_promote_route(DomainLevel.POLY, DomainLevel.POLY, wrap_as_comp_type_promotion(x_to_poly))
	TypeGraph.register_promote_route(DomainLevel.FRAC, DomainLevel.POLY, wrap_as_comp_type_promotion(x_to_poly))

	TypeGraph.register_promote_route(DomainLevel.NIL, DomainLevel.FRAC, wrap_as_comp_type_promotion(create_to_polyfractype_promote([lambda node, cache: None])))
	TypeGraph.register_promote_route(DomainLevel.INT, DomainLevel.FRAC, wrap_as_comp_type_promotion(create_to_polyfractype_promote([lambda node, cache: None])))
	TypeGraph.register_promote_route(DomainLevel.RAT, DomainLevel.FRAC, wrap_as_comp_type_promotion(create_to_polyfractype_promote([lambda node, cache: None])))
	TypeGraph.register_promote_route(DomainLevel.CPLX, DomainLevel.FRAC, wrap_as_comp_type_promotion(create_to_polyfractype_promote([lambda node, cache: None])))
	TypeGraph.register_promote_route(DomainLevel.POLY, DomainLevel.FRAC, wrap_as_comp_type_promotion(create_to_polyfractype_promote([lambda node, cache: None])))
	TypeGraph.register_promote_route(DomainLevel.FRAC, DomainLevel.FRAC, wrap_as_comp_type_promotion(create_to_polyfractype_promote([frac_promote_bias])))

	TypeGraph.register_fallback_route(DomainLevel.POLY, wrap_as_comp_type_fallback(create_composite_type_fallback([poly_fallback_bias_phase0, poly_fallback_bias_phase1])))
	TypeGraph.register_fallback_route(DomainLevel.FRAC, wrap_as_comp_type_fallback(create_composite_type_fallback([frac_fallback_bias_phase0, frac_fallback_bias_phase1])))

# Setup TypeGraph for routing
bootstrap_type_graph()
