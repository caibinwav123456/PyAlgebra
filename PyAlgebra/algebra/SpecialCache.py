from __future__ import annotations
from .BaseList import BaseList
from .FlagsEnum import FlagsEnum
from enum import auto

class SpecialCacheStatus(FlagsEnum):
	ALGEBRA_OBJ_NOT_STRICTLY_ALIGNED = auto()

class special_cache:
	def __init__(self,bases=None,ok=False):
		self.bases=bases
		self.ok=ok
		self.flags=0
		self.status_flags=0

	def __bool__(self):
		return not self.ok

	def link(self, other : special_cache):
		if other is None:
			return
		self.bases=BaseList.hinge(self.bases,other.bases,self.last)
