# =========================================================
# FILE: PolyEngine.py
# =========================================================
from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, DebugLevel, RuntimeConfig
from .BaseList import BaseList
from .Ring import Ring
from .DomainLevel import DomainLevel
from .TraitFlags import TraitFlags

def CalcFullBaseChain(node: AlgebraicWrapper, bases_extra: BaseList=None, **kwargs) -> tuple[BaseList, BaseList]:
	"""
	Traverses the composite DAG to extract the complete topological variable chain.
	Why: Required to dynamically reconstruct the multi-variable dimensions (BaseList) 
	during cross-domain promotion and topological alignment.
	"""
	r = node
	bl = None
	cur = None
	tail = None
	bases = bases_extra

	if kwargs.get("fullvarmap", False):
		return VerifyAlgebraTree(node, bases_extra, kwargs.get("verify_vmap", False), True)
	if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_FULL and not kwargs.get("nested", False):
		VerifyAlgebraTree(node, bases_extra, kwargs.get("verify_vmap", False))

	while True:
		start = False
		if bases:
			if not bl:
				bl = bases
				cur = bases
				start = True
			else:
				cur.next = bases
			tail = None

		if not (r.trait_flags & TraitFlags.COMPOSITE):
			verify(cur, AlgebraError.TRAIT_NOT_ALIGNED)
			break

		bhas_item = False
		for item, _ in r:
			bhas_item = True
			break
		if not bhas_item:
			break

		if bases:
			if start:
				cur, tail = BaseList.get_copy(cur)
				bl = cur
			else:
				cur.next, tail = BaseList.get_copy(cur.next)
			cur = tail

		bcom = item.trait_flags & TraitFlags.COMPOSITE
		var_map = r.var_map if (r.trait_flags & TraitFlags.COMPOSITE) and not kwargs.get("novarmap", False) else []
		l = BaseList(item.domain, item.base_d if bcom else 0, var_map, None)

		if not bl:
			bl = l
			cur = l
		else:
			cur.next = l
			cur = cur.next
		tail = cur

		if not bcom:
			break

		r = item.wrappernode
		bases = item.bases

	tail = cur
	if tail:
		while tail.next:
			tail = tail.next

	return bl, tail

def _push_in_stack_(base: BaseList, l: list[BaseList], index: int, delim: int, collect_varmap: bool = False) -> tuple[int, int]:
	"""
	Pushes a topological base level into the verification stack.
	Why: Acts as the state transition function for the Deterministic Finite Automaton (DFA) 
	validating the structural integrity of the DAG.
	"""
	if len(l) < index + 1:
		verify((delim & 2) == 0, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(index == len(l), AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		if l:
			verify(base.domain == l[-1].base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		if collect_varmap:
			l.append(BaseList(base.domain, base.base_d, base.var_map, None))
			if len(l)>1:
				l[-2].next = l[-1]
		else:
			l.append(base)
	else:
		verify(l[index] == base, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		if collect_varmap:
			l[index].var_map = sorted(set(l[index].var_map) | set(base.var_map))
	index += 1
	return index, 1 | (delim & 2)

def _pop_back_stack_(l: list[BaseList], index: int, delim: int) -> tuple[int, int]:
	"""Pops a topological base level from the DFA verification stack."""
	verify(not ((delim & 1) and index != len(l)), AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	index -= 1
	return index, 2

def _sub_verify_tree_(l: list[BaseList], index: int, delim: int, node: AlgebraicWrapper, bases_extra: BaseList, collect_varmap: bool = False) -> tuple[int, int]:
	"""
	Executes a Depth-First Search (DFS) to verify the structural consistency of the DAG.
	Why: Prevents cyclic dependencies and dimension mismatches from corrupting memory 
	during complex algebraic evaluations.
	"""
	if bases_extra:
		bases = bases_extra
		# inv_bases = None
		while bases:
			index, delim = _push_in_stack_(bases, l, index, delim, collect_varmap)
			# inv_bases = BaseList(bases.domain, bases.base_d, bases.var_map, inv_bases)
			bases = bases.next

	bcom = node.trait_flags & TraitFlags.COMPOSITE
	if bcom:
		for item, _ in node:
			verify(node.base_d == item.domain, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
			bsubcom = bool(item.trait_flags & TraitFlags.COMPOSITE)
			cur = BaseList(item.domain, item.base_d if bsubcom else 0, [], None)
			index, delim = _push_in_stack_(cur, l, index, delim, collect_varmap)
			if bsubcom:
				index, delim = _sub_verify_tree_(l, index, delim, item.wrappernode, item.bases)
			index, delim = _pop_back_stack_(l, index, delim)

	if bases_extra:
		bases = bases_extra
		# bases = inv_bases
		while bases:
			index, delim = _pop_back_stack_(l, index, delim)
			bases = bases.next

	return index, delim

def VerifyAlgebraTree(node: AlgebraicWrapper, bases_extra: BaseList=None, verify_varmap: bool=False, output_full_varmap: bool=False) -> BaseList:
	l = []
	i = 0
	delim = 0
	i, delim = _sub_verify_tree_(l, i, delim, node, bases_extra, output_full_varmap)

	if not l:
		return None

	if verify_varmap and len(l)>1:
		varset = set()
		length = 0
		for base in l:
			varlen = len(base.var_map)
			varset = varset | set(base.var_map)
			newlen = len(varset)
			verify(length+varlen==newlen, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED, l)
			length = newlen

	return l[0] if output_full_varmap else None

def CalcFullBaseChainOnRing(ring: Ring, **kwargs) -> tuple[BaseList, BaseList]:
	verify(ring.trait_flags & TraitFlags.COMPOSITE, AlgebraError.TRAIT_NOT_ALIGNED)
	if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
		VerifyAlgebraTreeOnRing(ring)
	l, last = CalcFullBaseChain(ring.wrappernode, ring.bases, nested = True, **kwargs)
	l = BaseList(ring.domain, ring.base_d, [], l)
	return l, last

def VerifyAlgebraTreeOnRing(ring: Ring, verify_varmap: bool=False):
	verify(ring.trait_flags & TraitFlags.COMPOSITE, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	if ring.bases:
		verify(ring.bases.domain == ring.base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	else:
		node = ring.wrappernode
		verify(node.trait_flags & TraitFlags.COMPOSITE, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(node.domain == ring.domain, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(node.base_d == ring.base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	VerifyAlgebraTree(ring.wrappernode, ring.bases, verify_varmap)
