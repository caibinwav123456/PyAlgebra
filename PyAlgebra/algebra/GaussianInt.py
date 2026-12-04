# =========================================================
# FILE: GaussianInt.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify
from .RingType import ReductionIntf

class GaussianInt(ReductionIntf):
	"""
	Concrete representation of Gaussian integers (Z[i]), the Euclidean domain of
	complex numbers whose real and imaginary parts are both rational integers.
	"""
	def __init__(self, nRe: int, nIm: int):
		verify(type(nRe) is int and type(nIm) is int, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, nRe, nIm)
		self.nRe = nRe
		self.nIm = nIm

	def __repr__(self) -> str:
		"""Returns the canonical string formatting of the Gaussian integer, isolating pure reals when applicable."""
		strre = self.nRe.__repr__()
		if not self.nIm:
			return strre
		strim = self.nIm.__repr__()
		return f"IntC~({strre},{strim})"

	def __add__(self, other: GaussianInt) -> GaussianInt:
		"""Implements component-wise addition over the ring of Gaussian integers Z[i]."""
		return GaussianInt(self.nRe + other.nRe, self.nIm + other.nIm)

	def __sub__(self, other: GaussianInt) -> GaussianInt:
		"""Implements component-wise subtraction over the ring of Gaussian integers Z[i]."""
		return GaussianInt(self.nRe - other.nRe, self.nIm - other.nIm)

	def __mul__(self, other: GaussianInt) -> GaussianInt:
		"""Implements exact Gaussian integer multiplication adhering to i^2 = -1."""
		return GaussianInt(self.nRe * other.nRe - self.nIm * other.nIm, self.nRe * other.nIm + self.nIm * other.nRe)

	def __neg__(self) -> GaussianInt:
		"""Computes the unique additive inverse element by negating both real and imaginary parts."""
		return GaussianInt(-self.nRe, -self.nIm)

	def __eq__(self, other: GaussianInt) -> bool:
		"""Verifies structural and value equality across real and imaginary integer components."""
		if self is other:
			return True
		return self.nRe == other.nRe and self.nIm == other.nIm

	# --- Algebraic Reduction Support ---

	def is_unit(self):
		"""Returns True iff the Gaussian norm (a^2 + b^2) equals 1 (i.e., +/-1 or +/-i)."""
		return self.nRe**2 + self.nIm**2 == 1

	# Place Holder
	def _get_div_struct_(self) -> div_struct:
		return None

	# Place Holder
	def _get_num_den_(self) -> div_num_den:
		return None

	@staticmethod
	def _idivmod_nearest_(a: int, b: int) -> tuple[int, int]:
		sign = 1 if b>=0 else -1
		q, r = divmod(a, b)
		if abs(r<<1) > abs(b):
			q += 1
			r -= b
		return q, r

	def __divmod__(self, other: GaussianInt) -> tuple[GaussianInt, GaussianInt]:
		re = self.nRe*other.nRe+self.nIm*other.nIm
		im = self.nIm*other.nRe-self.nRe*other.nIm
		iden = other.nRe**2+other.nIm**2
		q1, _ = self._idivmod_nearest_(re, iden)
		q2, _ = self._idivmod_nearest_(im, iden)
		return GaussianInt(q1, q2), GaussianInt(self.nRe-(q1*other.nRe-q2*other.nIm), self.nIm-(q1*other.nIm+q2*other.nRe))

	def __floordiv__(self, other: GaussianInt) -> GaussianInt:
		"""Extracts the quotient by explicitly invoking the core __divmod__ contract."""
		quotient, _ = self.__divmod__(other)
		return quotient

	def __mod__(self, other: GaussianInt) -> GaussianInt:
		"""Extracts the remainder by explicitly invoking the core __divmod__ contract."""
		_, remainder = self.__divmod__(other)
		return remainder

	def __bool__(self) -> bool:
		"""Evaluates to False only if both the real and imaginary rational parts represent mathematical zeros."""
		return bool(self.nRe) or bool(self.nIm)
