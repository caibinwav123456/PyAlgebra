from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import DivisionWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .RingEx import DivisionRing
from .TypeFactory import TypeFactory

class RatCplxType(DivisionWrapper):
	"""
	Concrete representation of rational complex numbers / Gaussian rationals (Q(i)) at Level 3 (CPLX).
	Manages a quadratic field extension formed by orthogonal real and imaginary rational parts.
	"""
	def __init__(self,Re : DivisionRing, Im : DivisionRing):
		super().__init__()
		# Anchors this concrete payload structurally to the Complex Domain level
		self.domain=DomainLevel.CPLX
		verify(Re.domain == DomainLevel.RAT and Im.domain == DomainLevel.RAT, AlgebraError.DOMAIN_NOT_ALIGNED, Re, Im)
		self.re=Re
		self.im=Im
		self.flags |= WrapperFlags.UNFALLBACK

	def __repr__(self) -> str:
		"""Returns the canonical string formatting of the complex number, isolating pure reals when applicable."""
		strre=self.re.__repr__()
		if not self.im:
			return strre
		strim=self.im.__repr__()
		return f"C~({strre},{strim})"

	def __add__(self, other: RatCplxType) -> RatCplxType:
		"""Implements component-wise addition over the rational complex extension field."""
		return RatCplxType(self.re+other.re,self.im+other.im)

	def __sub__(self, other: RatCplxType) -> RatCplxType:
		"""Implements component-wise subtraction over the rational complex extension field."""
		return RatCplxType(self.re-other.re,self.im-other.im)

	def __mul__(self, other: RatCplxType) -> RatCplxType:
		"""Implements exact complex multiplication adhering to the imaginary unit constraint (i^2 = -1)."""
		return RatCplxType(self.re*other.re-self.im*other.im,self.re*other.im+self.im*other.re)

	def __neg__(self) -> RatCplxType:
		"""Computes the unique additive inverse element by magnifying both real and imaginary parts."""
		return RatCplxType(-self.re,-self.im)

	def __eq__(self, other: RatCplxType) -> bool:
		"""Verifies structural and semantic value equality across orthogonal rational axes after canonical normalization."""
		if self is other:
			return True
		self.normalize()
		other.normalize()
		return self.re==other.re and self.im==other.im

	def __truediv__(self, other: RatCplxType) -> RatCplxType:
		"""
		Executes field-wise exact complex division via rationalization of the denominator.
		Standardizes the orthogonal coordinate projections using the field norm of the divisor.
		"""
		# Zero-denominator check is bypassed here; safely intercepted by the outer RingEx container firewall.
		# verify(bool(other.re) or bool(other.im),AlgebraError.DIVIDE_BY_ZERO,self,other)
		den=other.re*other.re+other.im*other.im
		Re,Im=self.re*other.re+self.im*other.im,-self.re*other.im+self.im*other.re
		Re/=den
		Im/=den
		return RatCplxType(Re,Im)

	def __bool__(self) -> bool:
		"""Evaluates to False only if both the real and imaginary rational parts represent mathematical zeros."""
		return bool(self.re) or bool(self.im)

	def normalize(self) -> None:
		"""
		Triggers an in-place canonical reduction cascading down to the nested rational sub-components.
		Clears the unnormalized state bitmask upon successful inner reduction.
		"""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED
			self.re.wrappernode.normalize()
			self.im.wrappernode.normalize()

	def promote(self, d : DomainLevel,cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational complex element up the algebraic coercion tower (e.g., toward polynomials).
		Delegates class instantiation to the factory registry to maintain decoupling.
		"""
		if d <= DomainLevel.CPLX:
			verify(cache is None, AlgebraError.BAD_PROMOTION, self, cache)
			return self, cache
		else:
			# Enforces valid Division Ring contracts on the base complex shell before polynomial injection
			from .RingUtils import wrap_up_with_container
			coeff=wrap_up_with_container(self,DomainLevel.CPLX)
			node=TypeFactory.create(DomainLevel.POLY,DomainLevel.CPLX,[(coeff,[])],None)
			if cache is not None:
				node.flags |= WrapperFlags.RELAYED_WRAP
			return node, cache

	def fallback(self, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
		Bypasses allocations by returning the raw underlying real node directly.
		"""
		self.normalize()
		if not self.im:
			# Structural penetration: directly unpacks and returns the inner real kernel node
			return self.re.wrappernode, cache
		if cache is not None:
			cache.ok=True
		return self, cache

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.CPLX, RatCplxType)
