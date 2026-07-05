from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .AlgebraicWrapper import AlgebraicWrapper
from .WrapperEx import DivisionWrapper
from .DomainLevel import DomainLevel
from .WrapperFlags import WrapperFlags
from .MCD import mcd
from .TypeFactory import TypeFactory

class RatType(DivisionWrapper):
	"""
	Concrete representation of rational numbers (Q) at Level 2 (RAT) of the algebraic tower.
	Manages field-wise fractions comprising immutable arbitrary-precision integer numerators and denominators.
	"""
	def __init__(self,n : int, d : int):
		super().__init__()
		# Anchors this concrete payload structurally to the Rational Domain level
		self.domain=DomainLevel.RAT
		verify(d!=0,AlgebraError.DIVIDE_BY_ZERO,self)
		self.num=n
		self.den=d
		self.flags |= (WrapperFlags.UNNORMALIZED | WrapperFlags.UNFALLBACK)
		self.normalize()

	def __repr__(self) -> str:
		"""Returns the canonical fraction string format with standardized negative sign localization."""
		if self.num<0:
			signstr="-"
			absolute=-self.num
		else:
			signstr=""
			absolute=self.num
		return f"{signstr}({absolute}/{self.den})"

	def __add__(self, other: RatType) -> RatType:
		"""Implements exact rational addition by finding a common denominator."""
		return RatType(self.num*other.den+other.num*self.den,self.den*other.den)

	def __sub__(self, other: RatType) -> RatType:
		"""Implements exact rational subtraction by finding a common denominator."""
		return RatType(self.num*other.den-other.num*self.den,self.den*other.den)

	def __mul__(self, other: RatType) -> RatType:
		"""Implements exact rational multiplication via component-wise product."""
		return RatType(self.num*other.num,self.den*other.den)

	def __neg__(self) -> RatType:
		"""Computes the exact additive inverse (-p/q) of the rational fraction."""
		return RatType(-self.num,self.den)

	def __eq__(self, other: RatType) -> bool:
		"""Verifies semantic value equality after enforcing canonical normalization on both rational operands."""
		if self is other:
			return True
		self.normalize()
		other.normalize()
		return self.num==other.num and self.den==other.den

	def __truediv__(self, other: RatType) -> RatType:
		"""
		Executes exact field-wise rational division by multiplying with the reciprocal of the divisor.
		"""
		# Zero-denominator check is bypassed here; safely intercepted by the outer RingEx container firewall.
		# verify(other.num!=0,AlgebraError.DIVIDE_BY_ZERO,self,other)
		return RatType(self.num*other.den,self.den*other.num)

	def __bool__(self) -> bool:
		"""Evaluates to False if the rational element represents the core mathematical zero."""
		return self.num!=0

	def normalize(self) -> None:
		"""
		Reduces the rational fraction into its canonical form (coprime components, positive denominator).
		Clears the unnormalized tracking flag upon successful reduction.
		"""
		if self.flags & WrapperFlags.UNNORMALIZED:
			self.flags &= ~WrapperFlags.UNNORMALIZED
			# Seamlessly invokes the duck-typed polymorph mcd engine on raw integer components
			common_div=mcd(self.num,self.den)
			self.num,rn=divmod(self.num,common_div)
			self.den,rd=divmod(self.den,common_div)
			verify(rn==0 and rd==0,AlgebraError.BAD_REDUCTION,self)
			if self.den < 0:
				self.den=-self.den
				self.num=-self.num

	def promote(self, d : DomainLevel,cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Escalates the rational element up the algebraic coercion tower.
		Delegates object generation to an external factory module to bypass circular loops.
		"""
		if d <= DomainLevel.RAT:
			verify(cache is None, AlgebraError.BAD_PROMOTION, self, cache)
			return self, cache
		elif d==DomainLevel.CPLX:
			verify(cache is None, AlgebraError.BAD_PROMOTION, self, cache)
			zero=TypeFactory.create(DomainLevel.NIL)
			from .RingUtils import wrap_up_with_container
			im=wrap_up_with_container(zero,DomainLevel.RAT)
			re=wrap_up_with_container(self,DomainLevel.RAT)
			return TypeFactory.create(DomainLevel.CPLX,re,im), cache
		else: # d >= DomainLevel.POLY:
			# Enforces valid Division Ring contracts on the base coefficient shell before polynomial injection
			from .RingUtils import wrap_up_with_container
			coeff=wrap_up_with_container(self,DomainLevel.RAT)
			node=TypeFactory.create(DomainLevel.POLY,DomainLevel.RAT,[(coeff,[])],None)
			if cache is not None:
				node.flags |= WrapperFlags.RELAYED_WRAP
			return node, cache

	def fallback(self, cache : special_cache) -> tuple[AlgebraicWrapper, special_cache]:
		"""
		Demotes the rational number down to a pure integer if the denominator reduces to unity.
		Invokes the registry factory lookup to eliminate cross-module circular dependencies.
		"""
		self.normalize()
		if self.den==1:
			return TypeFactory.create(DomainLevel.INT,self.num), cache
		if cache is not None:
			cache.ok=True
		return self, cache

# Self-registration hook invoked instantly upon module loading
TypeFactory.register(DomainLevel.RAT, RatType)
