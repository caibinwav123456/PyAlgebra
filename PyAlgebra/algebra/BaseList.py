# =========================================================
# FILE: BaseList.py
# =========================================================
from __future__ import annotations
from .DomainLevel import get_trait_with_domain

class BaseList:
	"""
	A Persistent Data Structure representing the topological variable chain of a composite DAG.
	Why: Maintains the dimensional hierarchy (e.g., x -> y -> z) for multi-variable polynomials.
	Designed to be strictly immutable to prevent Aliasing Bugs across shared memory nodes.
	"""
	def __init__(self, domain: DomainLevel, base_d: DomainLevel, var_map=None, bases: BaseList=None):
		super().__init__()
		self.domain = domain
		self.base_d = base_d
		self.var_map = var_map if var_map is not None else []
		self.next = bases

	def __repr__(self) -> str:
		debug_info = ""
		cur = self
		while cur is not None:
			strinfo = f"[{cur.domain}, {cur.base_d}, {cur.var_map}]"
			if not debug_info:
				debug_info = strinfo
			else:
				debug_info += f" -> {strinfo}"
			cur = cur.next
		return debug_info

	@staticmethod
	def tail(self):
		"""Traverses the topological chain to locate the terminal base node."""
		if self is None:
			return None
		t = self
		while t.next is not None:
			t = t.next
		return t

	@staticmethod
	def get_copy(self, base: BaseList=None) -> tuple[BaseList, BaseList]:
		"""
		Executes a highly optimized deep copy of the linked list up to a specified node.
		Why: Enforces Immutability and Copy-On-Write (CoW) semantics. In a DAG-based CAS, 
		topological chains are structurally shared. In-place mutation would cause catastrophic 
		aliasing bugs across independent algebraic expressions.

		Optimization: Bypasses Python's heavy `copy.copy()` module in favor of direct 
		constructor invocation, significantly reducing CPU cycle overhead.
		"""
		bl = None
		tail = None
		cur = self
		while cur is not None:
			cpl = BaseList(cur.domain, cur.base_d, cur.var_map, None)
			if not bl:
				bl = cpl
				tail = cpl
			else:
				tail.next = cpl
				tail = tail.next
			if cur is base:
				break
			cur = cur.next
		return bl, tail

	def __eq__(self, other: BaseList) -> bool:
		"""Evaluates strict structural isomorphism between two topological nodes."""
		if self is other:
			return True
		if other is None:
			return False
		return self.domain == other.domain and self.base_d == other.base_d

	@staticmethod
	def equal_list(self, other: BaseList, **kwargs) -> bool:
		"""Evaluates deep structural isomorphism across the entire topological chain."""
		this_list = self
		other_list = other
		end = kwargs.get("end", None)
		only_domain = kwargs.get("only_domain", False)
		while True:
			if end is not None:
				if this_list is end:
					if only_domain:
						return this_list.domain == other_list.domain
					else:
						return this_list.__eq__(other_list)
			else:
				if this_list is None and other_list is None:
					return True
				elif this_list is None or other_list is None:
					return False
			if only_domain:
				if this_list.domain != other_list.domain:
					return False
			else:
				if not this_list.__eq__(other_list):
					return False
			this_list = this_list.next
			other_list = other_list.next
		# Should never reach here

	@staticmethod
	def zip(l1: BaseList, l2: BaseList, traits: DomainLevel=0, find_last_with_trait: bool=False) -> tuple[BaseList, BaseList]:
		"""
		Executes a topological zip operation to align two multi-variable base chains.
		Why: Identifies the Lowest Common Ancestor (LCA) in the dimensional hierarchy,
		ensuring that binary operations (like addition) correctly align variables (e.g., x with x).
		When `find_last_with_trait` is True, locates the deepest common node satisfying `traits`.
		"""
		cur1, f1 = l1, None
		cur2, f2 = l2, None
		if find_last_with_trait:
			last1, last2 = cur1, cur2
		while True:
			if cur1 is None or cur2 is None or cur1.domain != cur2.domain:
				return (f1, f2) if not find_last_with_trait else (last1, last2)
			d = cur1.domain
			if traits != 0:
				if find_last_with_trait:
					if get_trait_with_domain(d, traits):
						last1, last2 = cur1, cur2
				else:
					if not get_trait_with_domain(d, traits):
						return f1, f2
			f1, cur1 = cur1, cur1.next
			f2, cur2 = cur2, cur2.next
		# Should never reach here

	@staticmethod
	def hinge(self, other: BaseList, tail: BaseList=None) -> BaseList:
		"""
		Concatenates two topological chains using Persistent Data Structure principles.
		Why: Copies the prefix (self) to prevent aliasing, but structurally shares the 
		suffix (other), achieving optimal memory reuse without sacrificing immutability.
		"""
		if self is None:
			return other
		if other is None:
			if tail is None or tail.next is None: 
				return self
		first, last = BaseList.get_copy(self, tail)
		last.next = other
		return first
