# =========================================================
# FILE: AlgebraicWrapper.py
# =========================================================
from __future__ import annotations
from abc import abstractmethod
from .RingType import RingType
from .DomainLevel import *
from .WrapperFlags import WrapperFlags
from .SpecialCache import special_cache

class AlgebraicWrapper(RingType):
	"""
	Abstract backbone dictating the structural transformation lifecycle for nested mathematical kernels.
	Why: Enforces strict invariants for state normalization, upward type coercion (promotion), 
	and maximal structural collapse (fallback) across the algebraic DAG.
	"""
	def __init__(self):
		# Enforces root setup without passing arguments to object.__init__ to maintain MRO integrity
		super().__init__()
		self.flags=0
		self.trait_flags=0

	# --- Transformation and Reduction ---

	@abstractmethod
	def normalize(self) -> None:
		"""
		Transforms internal node representations into their canonical mathematical forms.
		Why: Executes in-place simplifications (e.g., polynomial term grouping) to ensure 
		deterministic equality checks and prevent memory bloat.
		"""
		pass

	@abstractmethod
	def promote(self, d : DomainLevel, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Coerces the active payload up the coercion tower toward a specific target domain level.
		Why: Ensures operands are topologically aligned before binary operations are executed.
		"""
		pass

	@abstractmethod
	def fallback(self, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Attempts to demote the active payload down to a lower, simpler mathematical domain.
		Why: Executes 'Maximal Collapse' to aggressively reclaim memory and simplify 
		subsequent calculations (e.g., Rational(4,1) -> Integer(4)).
		"""
		pass

	@staticmethod
	def _dispatch_promotion_(r : AlgebraicWrapper, d : DomainLevel, promote_cache : special_cache) -> AlgebraicWrapper:
		"""
		Loops the promotion pipeline upward until the object satisfies the domain target.
		[Deprecation Note]: Slated for removal once the O(1) TypeGraph matrix fully supersedes chain routing.
		"""
		res=r
		cache=promote_cache
		if cache is not None:
			if not cache:
				return r
		elif r.domain>=d:
			return r
		level=res.domain
		while True:
			res,cache=res.promote(d,cache)
			if cache is not None:
				if not cache:
					break
			elif res.domain==d or res.domain==level or res.domain>=MAX_DOMAIN_LEVEL:
				break
			level=res.domain
		res.flags |= WrapperFlags.UNFALLBACK
		return res

	@staticmethod
	def _dispatch_fallback_(r : AlgebraicWrapper, fallback_cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Loops the demotion pipeline downward until the node stabilizes into its simplest possible domain.
		[Deprecation Note]: Slated for removal once the O(1) TypeGraph matrix fully supersedes chain routing.
		"""
		if not (r.flags&WrapperFlags.UNFALLBACK):
			return r, fallback_cache
		res=r
		cache=fallback_cache
		level=res.domain
		while True:
			res,cache=res.fallback(cache)
			if cache is not None:
				if not cache:
					break
			elif res.domain==level or res.domain<=MIN_DOMAIN_LEVEL:
				break
			level=res.domain
		res.flags &= ~WrapperFlags.UNFALLBACK
		return res, cache
