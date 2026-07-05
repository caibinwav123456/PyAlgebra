from __future__ import annotations
from abc import abstractmethod
from .RingType import RingType
from .DomainLevel import *
from .WrapperFlags import WrapperFlags

class AlgebraicWrapper(RingType):
	"""
	Abstract backbone managing structural transformation pipelines for nested math payloads.
	Enforces invariant behaviors for state normalization, promotion, and demotion down the tower.
	"""
	def __init__(self):
		# Enforces root setup without passing arguments to object.__init__
		super().__init__()
		self.flags=0
		self.trait_flags=0

	# --- Transformation and Reduction ---

	@abstractmethod
	def normalize(self) -> None:
		"""
		Transforms internal node representations into their canonical mathematical forms.
		Executes in-place simplifications (e.g., polynomial term grouping or fraction reduction).
		"""
		pass

	@abstractmethod
	def promote(self, d : DomainLevel) -> AlgebraicWrapper:
		"""
		Coerces the active payload up the coercion tower toward a specific target domain level.
		Returns a newly wrapped, higher-level element (e.g., Integer -> Rational).
		"""
		pass

	@abstractmethod
	def fallback(self) -> AlgebraicWrapper:
		"""
		Attempts to demote the active payload down to a lower, simpler mathematical domain.
		Returns a reduced node type if structural properties allow (e.g., Rational(4,1) -> Integer(4)).
		"""
		pass

	@staticmethod
	def _dispatch_promotion_(r : AlgebraicWrapper,d : DomainLevel) -> AlgebraicWrapper:
		"""Loops the promotion pipeline upward until the object satisfies or hits the domain target."""
		if r.domain>=d:
			return r
		level=r.domain
		res=r
		while True:
			res=res.promote(d)
			if res.domain==d or res.domain==level or res.domain>=MAX_DOMAIN_LEVEL:
				break
			level=res.domain
		res.flags |= WrapperFlags.UNFALLBACK
		return res

	@staticmethod
	def _dispatch_fallback_(r : AlgebraicWrapper) -> AlgebraicWrapper:
		"""Loops the demotion pipeline downward until the node stabilizes into its simplest possible domain."""
		if not (r.flags&WrapperFlags.UNFALLBACK):
			return r
		level=r.domain
		res=r
		while True:
			res=res.fallback()
			if res.domain==level or res.domain<=MIN_DOMAIN_LEVEL:
				break
			level=res.domain
		res.flags &= ~WrapperFlags.UNFALLBACK
		return res
