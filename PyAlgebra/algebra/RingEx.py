from __future__ import annotations
from .RingType import EuclideanTrait, DivisionTrait
from .Ring import Ring
from .DomainLevel import DomainLevel
from .AlgebraicWrapper import AlgebraicWrapper
from .TraitFlags import TraitFlags
from .NilType import NilType
from .Utility import verify
from .AlgebraError import AlgebraError

class EuclideanRing(Ring, EuclideanTrait):
	"""
	A specialized algebraic ring structure that supports Euclidean division.
	Guarantees the existence of a well-defined division-with-remainder mechanism via a valuation function.
	"""
	def __init__(self, node : AlgebraicWrapper, d : DomainLevel):
		# Initializes the container tracking structural restrictions using the unified abstract wrapper base
		super().__init__(node, d)
		self.trait_flags|=TraitFlags.EUCLIDEAN

	def __divmod__(self, other: EuclideanRing) -> tuple[EuclideanRing, EuclideanRing]:
		"""
		The primary calculation engine for simultaneous quotient and remainder extraction.
		Evaluates both targets in a single operation to minimize pipeline allocation overhead.
		"""
		# Explicitly requests trait promotion to align operands within a valid Euclidean domain
		r1_pro,r2_pro=Ring._check_and_promote_(self,other,True)
		verify(bool(r2_pro),AlgebraError.DIVIDE_BY_ZERO,self,other)
		if not r1_pro:
			quotient,reminder=r1_pro,r1_pro
		else:
			quotient,reminder=r1_pro.__divmod__(r2_pro)
			quotient=AlgebraicWrapper._dispatch_fallback_(quotient)
			reminder=AlgebraicWrapper._dispatch_fallback_(reminder)
		verify(quotient.domain<=self.domain and reminder.domain<=self.domain,AlgebraError.DOMAIN_NOT_ALIGNED,self,other)
		return self._gen_ring_(quotient,self.domain), self._gen_ring_(reminder,self.domain)

	def _specified_check_(self, other : EuclideanRing) -> bool:
		"""Polymorphicly overrides the base contract to enforce operational constraints on Euclidean elements."""
		if not super()._specified_check_(other):
			return False
		return bool(self.trait_flags&TraitFlags.EUCLIDEAN)

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve Euclidean trait constraints."""
		return EuclideanRing(node, d)

class DivisionRing(Ring, DivisionTrait):
	"""
	A specialized algebraic structure where every non-zero element has a multiplicative inverse.
	Provides the core container logic for algebraic field extensions such as rationals and complex rationals.
	"""
	def __init__(self, node : AlgebraicWrapper, d : DomainLevel):
		# Initializes the container tracking structural restrictions using the unified abstract wrapper base
		super().__init__(node, d)
		self.trait_flags|=TraitFlags.DIVISION

	def __truediv__(self, other: DivisionRing) -> DivisionRing:
		"""
		Executes exact field-wise division by multiplying with the inverse of the denominator.
		Raises an algebraic division-by-zero error if the denominator is a verified zero element.
		"""
		# Explicitly requests trait promotion to align operands within a valid division ring or field
		r1_pro,r2_pro=Ring._check_and_promote_(self,other,True)
		verify(bool(r2_pro),AlgebraError.DIVIDE_BY_ZERO,self,other)
		if not r1_pro:
			res=r1_pro
		else:
			res=r1_pro/r2_pro
			res=AlgebraicWrapper._dispatch_fallback_(res)
		verify(res.domain<=self.domain,AlgebraError.DOMAIN_NOT_ALIGNED,self,other)
		return self._gen_ring_(res,self.domain)

	def _specified_check_(self, other : DivisionRing) -> bool:
		"""Polymorphicly overrides the base contract to enforce operational constraints on division ring elements."""
		if not super()._specified_check_(other):
			return False
		return bool(self.trait_flags&TraitFlags.DIVISION)

	def _gen_ring_(self, node : AlgebraicWrapper=NilType(), d : DomainLevel=DomainLevel.NIL) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve division ring trait constraints."""
		return DivisionRing(node, d)

class CompRing(Ring):
	"""
	A specialized algebraic shell wrapper tracking elements that exhibit a composite structural topology.
	Maintains multi-variable and multi-component algebraic boundaries down the coercion tower.
	"""
	def __init__(self, node : AlgebraicWrapper, d : DomainLevel):
		# Initializes the container tracking structural restrictions
		super().__init__(node, d)
		self.trait_flags|=TraitFlags.COMPOSITE

	def _specified_check_(self, other : CompRing) -> bool:
		"""Polymorphicly overrides the base contract to enforce operational constraints on composite elements."""
		if not super()._specified_check_(other):
			return False
		return bool(self.trait_flags&TraitFlags.COMPOSITE)

	def _gen_ring_(self, node : AlgebraicWrapper=NilType(), d : DomainLevel=DomainLevel.NIL) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve composite ring trait constraints."""
		return CompRing(node, d)

class EuclideanCompRing(EuclideanRing,CompRing):
	"""
	A specialized algebraic shell hybridizing Euclidean domain behaviors with a composite multi-component topology.
	Acts as the primary type-safety container for high-level polynomial ring elements (POLY).
	"""
	def __init__(self, node : AlgebraicWrapper, d : DomainLevel):
		# Initializes the container tracking structural restrictions using a linearized C3 MRO hierarchy
		super().__init__(node, d)

	def _specified_check_(self, other : EuclideanCompRing) -> bool:
		"""Cascades capability verification down the MRO chain to validate joint Euclidean and composite properties."""
		return super()._specified_check_(other)

	def _gen_ring_(self, node : AlgebraicWrapper=NilType(), d : DomainLevel=DomainLevel.NIL) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve Euclidean composite traits."""
		return EuclideanCompRing(node, d)

class DivisionCompRing(DivisionRing,CompRing):
	"""
	A specialized algebraic shell hybridizing field-wise division traits with a composite multi-component topology.
	Acts as the primary type-safety container for high-level rational function fraction elements (FRAC).
	"""
	def __init__(self, node : AlgebraicWrapper, d : DomainLevel):
		# Initializes the container tracking structural restrictions using a linearized C3 MRO hierarchy
		super().__init__(node, d)

	def _specified_check_(self, other : DivisionCompRing) -> bool:
		"""Cascades capability verification down the MRO chain to validate joint division and composite properties."""
		return super()._specified_check_(other)

	def _gen_ring_(self, node : AlgebraicWrapper=NilType(), d : DomainLevel=DomainLevel.NIL) -> Ring:
		"""Virtual factory method overriding the base Ring constructor to preserve division composite traits."""
		return DivisionCompRing(node, d)
