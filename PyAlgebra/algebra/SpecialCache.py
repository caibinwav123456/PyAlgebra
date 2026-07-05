# =========================================================
# FILE: SpecialCache.py
# =========================================================
from __future__ import annotations
from .BaseList import BaseList
from .FlagsEnum import FlagsEnum
from enum import auto

class SpecialCacheStatus(FlagsEnum):
	ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED = auto()

class special_cache:
	"""
	A transient context object passed through the promotion and fallback pipelines.
	Why: Carries topological metadata (BaseList) across the Type Erasure boundary, 
	allowing raw kernels to reconstruct their multi-variable dimensions during coercion.
	"""
	def __init__(self, bases=None, ok=False):
		self.bases = bases
		self.ok = ok
		self.flags = 0
		self.status_flags = 0

	def __bool__(self):
		"""Evaluates to False if the cache has successfully resolved its topological routing."""
		return not self.ok

	def link(self, other: special_cache):
		"""
		Fuses two topological cache contexts.
		Why: Employs the BaseList.hinge mechanism to safely concatenate dimensional 
		chains without triggering aliasing mutations in the shared DAG.
		"""
		if other is None:
			return
		self.bases = BaseList.hinge(self.bases, other.bases, self.last)
