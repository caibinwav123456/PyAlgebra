from __future__ import annotations
from .AlgebraError import AlgebraError
from .Utility import verify, DebugLevel, DEBUG_LEVEL
from .BaseList import BaseList
from .Ring import Ring
from .DomainLevel import DomainLevel
from .TraitFlags import TraitFlags

def CalcFullBaseChain(node : AlgebraicWrapper, bases_extra : BaseList=None, nested=False) -> tuple[BaseList, BaseList]:
	r=node
	cur=None
	end=None
	bases=bases_extra

	if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL and not nested:
		VerifyAlgebraTree(node, bases_extra)

	while True:
		start=False
		if bases:
			if not cur:
				cur=bases
				end=cur
				start=True
			else:
				tmp1, tmp2=BaseList.get_copy(bases)
				tmp2.next=cur
				cur=tmp1

		if not (r.trait_flags & TraitFlags.COMPOSITE):
			verify(cur, AlgebraError.TRAIT_NOT_ALIGNED)
			break

		bhas_item=False
		for item,_ in r:
			bhas_item=True
			break
		if not bhas_item:
			break

		# 如果item有bases不要上，如果comp没bases要上，如果不comp一定没bases也要上
		bcom = item.trait_flags & TraitFlags.COMPOSITE
		bbase=bcom and item.bases 
		if (not bbase) or (not bcom):
			var_map = item.wrappernode.var_map if item.wrappernode.trait_flags & TraitFlags.COMPOSITE else None
			start=not cur
			cur = BaseList(item.domain,item.base_d if bcom else 0,var_map,cur)
			if start:
				end=cur

		if not bcom:
			break

		r=item.wrappernode
		bases=item.bases

	if end:
		while end.next:
			end=end.next

	return cur, end

def _push_in_stack_(base : BaseList, l : list[BaseList], index : int, delim : int) -> tuple[int, int]:
	if len(l)<index+1:
		verify((delim & 2)==0, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(index==len(l), AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(base.domain==l[index].base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		l.append(base)
	else:
		verify(l[index]==base, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	index+=1
	return index, 1 | (delim & 2)

def _pop_back_stack_(l: list[BaseList], index: int, delim: int) -> tuple[int, int]:
	verify(not ((delim & 1) and index!=len(l)), AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	index-=1
	return index, 2

def _sub_verify_tree_(l : list[BaseList], index : int, delim : int, node : AlgebraicWrapper, bases_extra : BaseList) -> tuple[int, int]:
	if bases_extra:
		bases=bases_extra
		while bases:
			index, delim = _push_in_stack_(bases, l, index, delim)
			bases=bases.next

	bcom = node.trait_flags & TraitFlags.COMPOSITE
	if bcom:
		for item,_ in node:
			verify(node.base_d==item.domain, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
			bsubcom=bool(item.trait_flags & TraitFlags.COMPOSITE)
			cur=BaseList(item.domain,item.base_d if bsubcom else 0,None,None)
			index, delim = _push_in_stack_(cur, l, index, delim)
			if bsubcom:
				index, delim = _sub_verify_tree_(l, index, delim, item.wrappernode, item.bases)
			index, delim = _pop_back_stack_(l, index, delim)

	if bases_extra:
		bases=bases_extra
		while bases:
			index, delim = _pop_back_stack_(l, index, delim)
			bases=bases.next

	return index, delim

def VerifyAlgebraTree(node : AlgebraicWrapper, bases_extra : BaseList=None):
	l=[]
	i=0
	delim=0
	i, delim = _sub_verify_tree_(l,i,delim,node,bases_extra)

def CalcFullBaseChainOnRing(ring: Ring) -> tuple[BaseList, BaseList]:
	verify(ring.trait_flags & TraitFlags.COMPOSITE, AlgebraError.TRAIT_NOT_ALIGNED)
	if DEBUG_LEVEL >= DebugLevel.DEBUG_FULL:
		VerifyAlgebraTreeOnRing(ring)
	if ring.bases:
		return CalcFullBaseChain(ring.wrappernode, ring.bases, True)
	l, last = CalcFullBaseChain(ring.wrappernode, ring.bases, True)
	var_map = ring.wrappernode.var_map if ring.wrappernode.trait_flags & TraitFlags.COMPOSITE else None
	l = BaseList(ring.domain,ring.base_d,var_map,l)
	return l, last

def VerifyAlgebraTreeOnRing(ring : Ring):
	verify(ring.trait_flags & TraitFlags.COMPOSITE, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	if ring.bases:
		verify(ring.bases.domain==ring.domain, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(ring.bases.base_d==ring.base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	else:
		node=ring.wrappernode
		verify(node.trait_flags & TraitFlags.COMPOSITE, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(node.domain==ring.domain, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
		verify(node.base_d==ring.base_d, AlgebraError.TREE_CONSISTENCY_CHECK_FAILED)
	VerifyAlgebraTree(ring.wrappernode, ring.bases)
