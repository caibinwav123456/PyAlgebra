# =========================================================
# FILE: RatType.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .RingType import div_struct, div_num_den
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import DivisionWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .MCD import mcd, lcm
from .TypeFactory import TypeFactory
from .TypeGraph import TypeGraph

class RatType(DivisionWrapper):
	"""
	Concrete representation of rational numbers (Q) at Level 2 (RAT).
	Why: Establishes the foundational Field of Fractions. Manages exact division 
	by maintaining immutable, coprime arbitrary-precision integer components.
	"""
	def __init__(self, n: int, d: int):
		super().__init__()
		self.domain = DomainLevel.RAT
		verify(d != 0, AlgebraError.DIVIDE_BY_ZERO, self)
		self.num = n
		self.den = d
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK)
		self.normalize()

	def __repr__(self) -> str:
		"""Returns the canonical fraction string format with standardized negative sign localization."""
		if self.num < 0:
			signstr = "-"
			absolute = -self.num
		else:
			signstr = ""
			absolute = self.num
		return f"{signstr}({absolute}/{self.den})"

	def __add__(self, other: RatType) -> RatType:
		"""Implements exact rational addition by finding a common denominator."""
		return RatType(self.num * other.den + other.num * self.den, self.den * other.den)

	def __sub__(self, other: RatType) -> RatType:
		"""Implements exact rational subtraction by finding a common denominator."""
		return RatType(self.num * other.den - other.num * self.den, self.den * other.den)

	def __mul__(self, other: RatType) -> RatType:
		"""Implements exact rational multiplication via component-wise product."""
		return RatType(self.num * other.num, self.den * other.den)

	def __neg__(self) -> RatType:
		"""Computes the exact additive inverse (-p/q) of the rational fraction."""
		return RatType(-self.num, self.den)

	def __eq__(self, other: RatType) -> bool:
		"""
		Verifies semantic value equality.
		Why: Enforces canonical normalization on both operands prior to comparison 
		to prevent false negatives (e.g., 1/2 vs 2/4).
		"""
		if self is other:
			return True
		self.normalize()
		other.normalize()
		return self.num == other.num and self.den == other.den

	def __truediv__(self, other: RatType) -> RatType:
		"""Executes exact field-wise rational division via reciprocal multiplication."""
		# Zero-denominator check is bypassed here; safely intercepted by the outer RingEx container firewall.
		# verify(other.num!=0,AlgebraError.DIVIDE_BY_ZERO,self,other)
		return RatType(self.num * other.den, self.den * other.num)

	def __bool__(self) -> bool:
		"""Evaluates to False if the rational element represents the core mathematical zero."""
		return self.num != 0

	# --- Special Ring Element ---

	def is_one(self) -> bool:
		return self.num == 1 and self.den == 1

	# --- Algebraic Reduction Support ---

	def is_unit(self) -> bool:
		return abs(self.num) == 1 and self.den == 1

	def _get_div_struct_(self) -> div_struct:
		"""
		Get the inner algebraic fractional structure of this ring type,
		includes numerator and denominator
		"""
		def comb_den(den1, den2):
			return lcm(den1, den2)
		def create_rat_type(num, den):
			from .RingUtils import wrap_up_with_container
			return wrap_up_with_container(RatType(num, den), DomainLevel.RAT, do_fallback=True)
		return div_struct(create_rat_type, None, comb_den, 1, 1)

	def _get_num_den_(self) -> div_num_den:
		"""
		Get the inner algebraic fractional structure of this ring type,
		includes numerator and denominator
		"""
		return div_num_den(self.num, self.den if abs(self.den)!=1 else None)

	def normalize(self) -> None:
		"""
		Reduces the rational fraction into its canonical form.
		Why: Ensures coprime components and a strictly positive denominator via the 
		generalized Euclidean algorithm (MCD), preventing integer overflow in deep DAGs.
		"""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED
			common_div = mcd(self.num, self.den)
			self.num, rn = divmod(self.num, common_div)
			self.den, rd = divmod(self.den, common_div)
			verify(rn == 0 and rd == 0, AlgebraError.BAD_DEMOTION, self)
			if self.den < 0:
				self.den = -self.den
				self.num = -self.num

	def promote(self, d: DomainLevel, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational element up the algebraic coercion tower.
		Delegates object generation to an external factory module to bypass circular loops.
		"""
		return TypeGraph.RoutePromote(DomainLevel.RAT, d, self, cache)

	def fallback(self, cache: special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Demotes the rational number down to a pure integer if the denominator reduces to unity.
		Invokes the registry factory lookup to eliminate cross-module circular dependencies.
		"""
		return TypeGraph.RouteFallback(DomainLevel.RAT, self, cache)

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.RAT, RatType)
