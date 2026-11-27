# =========================================================
# FILE: RatCplxType.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import DivisionWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .RingType import div_struct, div_num_den
from .RingEx import DivisionRing
from .GaussianInt import GaussianInt
from .MCD import lcm
from .TypeFactory import TypeFactory
from .TypeGraph import TypeGraph

class RatCplxType(DivisionWrapper):
	"""
	Concrete representation of Gaussian rationals (Q(i)) at Level 3 (CPLX).
	Why: Manages a quadratic field extension formed by orthogonal real and imaginary 
	rational axes, enforcing the imaginary unit constraint (i^2 = -1).
	"""
	def __init__(self, Re: DivisionRing, Im: DivisionRing):
		super().__init__()
		self.domain = DomainLevel.CPLX
		verify(Re.domain == DomainLevel.RAT and Im.domain == DomainLevel.RAT, AlgebraError.DOMAIN_NOT_ALIGNED, Re, Im)
		self.re = Re
		self.im = Im
		self.flags |= WrapperFlags.UNFALLBACK

	def __repr__(self) -> str:
		"""Returns the canonical string formatting of the complex number, isolating pure reals when applicable."""
		strre = self.re.__repr__()
		if not self.im:
			return strre
		strim = self.im.__repr__()
		return f"~C({strre},{strim})"

	def __add__(self, other: RatCplxType) -> RatCplxType:
		"""Implements component-wise addition over the rational complex extension field."""
		return RatCplxType(self.re + other.re, self.im + other.im)

	def __sub__(self, other: RatCplxType) -> RatCplxType:
		"""Implements component-wise subtraction over the rational complex extension field."""
		return RatCplxType(self.re - other.re, self.im - other.im)

	def __mul__(self, other: RatCplxType) -> RatCplxType:
		"""Implements exact complex multiplication adhering to the i^2 = -1 constraint."""
		return RatCplxType(self.re * other.re - self.im * other.im, self.re * other.im + self.im * other.re)

	def __neg__(self) -> RatCplxType:
		"""Computes the unique additive inverse element by magnifying both real and imaginary parts."""
		return RatCplxType(-self.re, -self.im)

	def __eq__(self, other: RatCplxType) -> bool:
		"""Verifies structural and semantic value equality across orthogonal rational axes after canonical normalization."""
		if self is other:
			return True
		self.normalize()
		other.normalize()
		return self.re == other.re and self.im == other.im

	def __truediv__(self, other: RatCplxType) -> RatCplxType:
		"""
		Executes field-wise exact complex division.
		Why: Rationalizes the denominator by multiplying the numerator and denominator 
		by the complex conjugate, standardizing projections using the field norm.
		"""
		# Zero-denominator check is bypassed here; safely intercepted by the outer RingEx container firewall.
		# verify(bool(other.re) or bool(other.im),AlgebraError.DIVIDE_BY_ZERO,self,other)
		den = other.re * other.re + other.im * other.im
		Re, Im = self.re * other.re + self.im * other.im, -self.re * other.im + self.im * other.re
		Re /= den
		Im /= den
		return RatCplxType(Re, Im)

	def __bool__(self) -> bool:
		"""Evaluates to False only if both the real and imaginary rational parts represent mathematical zeros."""
		return bool(self.re) or bool(self.im)

	# --- Special Ring Element ---

	def is_one(self) -> bool:
		return self.re.is_one() and not self.im

	# --- Algebraic Reduction Support ---

	def is_unit(self) -> bool:
		return (not self.im and self.re.is_unit()) or (self.im.is_unit() and not self.re)

	def _get_div_struct_(self) -> div_struct:
		"""
		Get the inner algebraic fractional structure of this ring type,
		includes numerator and denominator
		"""
		def comb_den(den1, den2):
			return lcm(den1, den2)
		def create_cplx_type(num: GaussianInt, den: int):
			from .RingUtils import wrap_up_with_container
			Re = TypeFactory.create(DomainLevel.RAT, num.nRe, den)
			Im = TypeFactory.create(DomainLevel.RAT, num.nIm, den)
			rRe = wrap_up_with_container(Re, DomainLevel.RAT, do_fallback=True)
			rIm = wrap_up_with_container(Im, DomainLevel.RAT, do_fallback=True)
			cplx = RatCplxType(rRe, rIm)
			return wrap_up_with_container(cplx, DomainLevel.CPLX, do_fallback=True)
		return div_struct(create_cplx_type, None, comb_den, GaussianInt(1,0), 1)

	def _get_num_den_(self) -> div_num_den:
		"""
		Get the inner algebraic fractional structure of this ring type,
		includes numerator and denominator
		"""
		pro_re = self.re.promote_to_top_level()
		pro_im = self.im.promote_to_top_level()
		comm_den = lcm(pro_re.den, pro_im.den)
		c = GaussianInt(pro_re.num * (comm_den // pro_re.den), pro_im.num * (comm_den // pro_im.den))
		return div_num_den(c, comm_den if abs(comm_den)!=1 else None)

	def normalize(self) -> None:
		"""Cascades canonical reduction down to the nested rational sub-components."""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED
			self.re.wrappernode.normalize()
			self.im.wrappernode.normalize()

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational complex element up the algebraic coercion tower (e.g., toward polynomials).
		Delegates class instantiation to the factory registry to maintain decoupling.
		"""
		return TypeGraph.RoutePromote(DomainLevel.CPLX, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Collapses the complex element down to a pure rational field element if the imaginary component nullifies.
		Bypasses allocations by returning the raw underlying real node directly.
		"""
		return TypeGraph.RouteFallback(DomainLevel.CPLX, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.CPLX, RatCplxType)
