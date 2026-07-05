from .RingType import RingType
from .AlgebraicWrapper import AlgebraicWrapper
from .DomainLevel import *
from .NilType import NilType
from .Utility import *
from .AlgebraError import *

class Ring(RingType):
	"""
	The outer mathematical shell wrapping inner algebraic objects.
	Acts as a type-safety firewall, keeping calculation domains aligned and verifying bounds.
	"""
	def __init__(self, node : AlgebraicWrapper=NilType(), d : DomainLevel=DomainLevel.NIL):
		# Initializes the container tracking structural restrictions
		super().__init__()
		self.flags=0
		self.trait_flags=0
		self.domain=d
		self.wrappernode=node

	def __repr__(self) -> str:
		return self.wrappernode.__repr__()

	# --- Fundamental Operators ---

	def __add__(self, other: Ring) -> Ring:
		"""
		Intercepts addition to evaluate identity shortcuts, promote operands, and bounds-check the result.
		"""
		r1_pro,r2_pro=Ring._check_and_promote_(self,other)
		if not r2_pro:
			return self
		elif not r1_pro:
			return other
		res=r1_pro+r2_pro
		res=AlgebraicWrapper._dispatch_fallback_(res)
		verify(res.domain<=self.domain,AlgebraError.DOMAIN_NOT_ALIGNED,self,other)
		return self._gen_ring_(res,self.domain)

	def __sub__(self, other: Ring) -> Ring:
		"""
		Intercepts subtraction to evaluate identity shortcuts, promote operands, and bounds-check the result.
		"""
		r1_pro,r2_pro=Ring._check_and_promote_(self,other)
		if not r2_pro:
			return self
		elif not r1_pro:
			return -other
		res=r1_pro-r2_pro
		res=AlgebraicWrapper._dispatch_fallback_(res)
		verify(res.domain<=self.domain,AlgebraError.DOMAIN_NOT_ALIGNED,self,other)
		return self._gen_ring_(res,self.domain)

	def __mul__(self, other: Ring) -> Ring:
		"""
		Intercepts multiplication to short-circuit zero annihilation and align calculation layers.
		"""
		r1_pro,r2_pro=Ring._check_and_promote_(self,other)
		if not r2_pro:
			return other
		elif not r1_pro:
			return self
		res=r1_pro*r2_pro
		res=AlgebraicWrapper._dispatch_fallback_(res)
		verify(res.domain<=self.domain,AlgebraError.DOMAIN_NOT_ALIGNED,self,other)
		return self._gen_ring_(res,self.domain)

	def __neg__(self) -> Ring:
		"""Delegates additive inversion to the active payload element and enforces directional trait constraints."""
		verify(self.wrappernode.domain<=self.domain,AlgebraError.DOMAIN_NOT_ALIGNED,self)
		# Intercepts unary transformations via an explicit capability verification check
		verify(self._specified_check_(self),AlgebraError.TRAIT_NOT_ALIGNED,self)
		if not self.wrappernode:
			return self
		res=-self.wrappernode
		res=AlgebraicWrapper._dispatch_fallback_(res)
		return self._gen_ring_(res,self.domain)

	def __eq__(self, other: Ring) -> bool:
		"""
		Verifies strict mathematical equality between two ring elements.
		Reduces both operands into their canonical forms before performing a structural comparison.
		"""
		if self is other:
			return True
		a=AlgebraicWrapper._dispatch_fallback_(self.wrappernode)
		b=AlgebraicWrapper._dispatch_fallback_(other.wrappernode)
		if a.domain != b.domain:
			return False
		r1_pro,r2_pro=Ring._check_and_promote_(self,other)
		if not r1_pro:
			return not r2_pro
		elif not r2_pro:
			return not r1_pro
		return r1_pro==r2_pro

	def __bool__(self) -> bool:
		"""Proxies truthiness directly down to the internal wrapped mathematical element."""
		return bool(self.wrappernode)

	# --- Transformation and Reduction ---

	def _gen_ring_(self, node: AlgebraicWrapper = NilType(), d: DomainLevel = DomainLevel.NIL) -> Ring:
		"""Factory method to instantiate a new Ring container wrapper with explicit domain constraints."""
		return Ring(node, d)

	def _specified_check_(self, other : Ring) -> bool:
		"""Defensive capability verification slot; acts as a standard passthrough hook for the base Ring container."""
		return True

	@staticmethod
	def _check_and_promote_(r1 : Ring, r2 : Ring, with_trait : bool=False) -> tuple[AlgebraicWrapper, AlgebraicWrapper]:
		"""
		Analyzes domain levels of wrapped nodes and promotes the lower operand to match the higher level.
		Conditionally applies algebraic trait verification to bypass expensive lookup tables for standard operations.
		"""
		verify(r1.domain==r2.domain,AlgebraError.DOMAIN_NOT_ALIGNED,r1,r2)
		verify(r1.wrappernode.domain<=r1.domain,AlgebraError.DOMAIN_NOT_ALIGNED,r1,r2)
		verify(r2.wrappernode.domain<=r2.domain,AlgebraError.DOMAIN_NOT_ALIGNED,r1,r2)
		# Enforces strict capability bitmask alignment prior to inner node extraction
		verify(r1.trait_flags==r2.trait_flags,AlgebraError.TRAIT_NOT_ALIGNED,r1,r2)
		# Executes custom subclass polymorphism verification logic via the dispatch slot
		verify(r1._specified_check_(r2),AlgebraError.TRAIT_NOT_ALIGNED,r1,r2)
		nil_involved=(r1.wrappernode.domain==DomainLevel.NIL or r2.wrappernode.domain==DomainLevel.NIL)
		if nil_involved:
			return r1.wrappernode,r2.wrappernode
		lcd=max(r1.wrappernode.domain,r2.wrappernode.domain)
		if with_trait:
			lcd=get_domain_with_trait(lcd,r1.trait_flags)
		verify(lcd>=0 and lcd<=r1.domain,AlgebraError.DOMAIN_NOT_ALIGNED,r1,r2)
		if r1.wrappernode.domain<lcd:
			r1_pro=AlgebraicWrapper._dispatch_promotion_(r1.wrappernode,lcd)
		else:
			r1_pro=r1.wrappernode
		if r2.wrappernode.domain<lcd:
			r2_pro=AlgebraicWrapper._dispatch_promotion_(r2.wrappernode,lcd)
		else:
			r2_pro=r2.wrappernode
		verify(r1_pro.domain==lcd and r2_pro.domain==lcd,AlgebraError.DOMAIN_NOT_ALIGNED,r1_pro,r2_pro)
		# Enforces strict bitmask consistency on post-promoted core payloads
		verify(r1_pro.trait_flags==r2_pro.trait_flags,AlgebraError.TRAIT_NOT_ALIGNED,r1,r2)
		return r1_pro,r2_pro

	def _transfer_domain_level_(self, d : DomainLevel) -> Ring:
		"""
		Forcibly morphs the outer safety domain boundary if the inner node complies with the target level constraints.
		Re-evaluates the resulting core node's capabilities to preserve specialized structural traits upon re-wrapping.
		"""
		if self.domain==d:
			return self
		res=AlgebraicWrapper._dispatch_fallback_(self.wrappernode)
		verify(res.domain<=d,AlgebraError.DOMAIN_CONFLICT,self,d)
		# Late-bind the container utility to polymorphicly regenerate the correct shell type
		from .RingUtils import wrap_up_with_container
		return wrap_up_with_container(res,d)

	def _get_real_level_(self) -> DomainLevel:
		"""Unwraps the internal expression element to evaluate its exact simplified mathematical domain."""
		res=AlgebraicWrapper._dispatch_fallback_(self.wrappernode)
		return res.domain

	def _can_transfer_to_level_(self, d : DomainLevel) -> bool:
		"""Queries whether the inner simplified entity can legally reside within a specified domain boundary."""
		return self._get_real_level_() <= d
