# ==============================================================================
# FILE: PolyMath.py (ALU Math Core - Fully Standardized)
# ==============================================================================
# DESCRIPTION:
# Central Arithmetic Logic Unit (ALU) for the single-threaded CAS engine.
# Highly optimized with Kronecker index shifting and post-order predication keys.
# Acts as the primary execution pipeline for high-dimensional DAG reductions.
# ==============================================================================

from __future__ import annotations
from typing import List, Tuple
from .AlgebraError import AlgebraError
from .Utility import verify
from .DomainLevel import DomainLevel
from .TraitFlags import TraitFlags

class VarMgr:
	"""
	Hardware-like variable topology manager.
	Orchestrates symbol layer synchronization and memory slot allocation.
	"""
	@staticmethod
	def UnionMap(vmap1: List[str], vmap2: List[str]) -> List[str]:
		"""Computes the sorted union of unique variable symbols in O(N log N) time."""
		return sorted(set(vmap1) | set(vmap2))

	@staticmethod
	def IntersectMap(vmap1: List[str], vmap2: List[str]) -> List[str]:
		"""Computes the sorted intersection of overlapping variable symbols in O(N log N) time."""
		return sorted(set(vmap1) & set(vmap2))

	@staticmethod
	def BuildTransientMap(from_map: List[str], to_map: List[str]) -> List[int]:
		"""Pre-computes a flat integer look-up table mapping old indices to the new aligned bus."""
		trans_map = []
		for var_name in from_map:
			new_position_idx = to_map.index(var_name) if var_name in to_map else -1
			trans_map.append(new_position_idx)
		return trans_map

	@staticmethod
	def BuildVarMap(varmap1: List[str], varmap2: List[str]) -> Tuple[List[str], List[int], List[int]]:
		"""Establishes full variable alignment by binding transient jumpers together."""
		verify(len(set(varmap1)) == len(varmap1), AlgebraError.BUILD_VMAP_FAILED, varmap1, varmap2)
		verify(len(set(varmap2)) == len(varmap2), AlgebraError.BUILD_VMAP_FAILED, varmap1, varmap2)
		varmap = VarMgr.UnionMap(varmap1, varmap2)
		map1 = VarMgr.BuildTransientMap(varmap1, varmap)
		map2 = VarMgr.BuildTransientMap(varmap2, varmap)
		verify(-1 not in map1 and -1 not in map2, AlgebraError.BUILD_VMAP_FAILED, varmap1, varmap2)
		return varmap, map1, map2

	@staticmethod
	def ReduceVarMap(poly: List[List], varmap: List[str]) -> Tuple[int]:
		"""Returns a boolean mask indicating which variables in varmap have non-zero exponents."""
		return tuple(any(term[1] and term[1][i]!=0 for term in poly) for i in range(0, len(varmap)))

class PolyMath:
	"""
	Central processing array managing multidimensional algebraic reductions.
	Enforces strict data cache boundary limits to protect single-threaded memory lanes.
	"""
	MAX_FLAT_MUL_ITER_ITEM_CNT = 256

	@staticmethod
	def SetMulWindowSize(n: int) -> None:
		"""Dynamically recalibrates the sliding window size for chunked batching."""
		PolyMath.MAX_FLAT_MUL_ITER_ITEM_CNT = n if n >= 16 else 16

	@staticmethod
	def IterExpandMul(a: List, b: List):
		"""
		SPECIFICATION - Adaptive Performance Gate:
		Bypasses heavy bounding loops for standard operations under the 256 threshold.
		Triggers a deterministic Cauchy diagonal sliding window for combinatorial safety.
		"""
		if len(a) * len(b) <= PolyMath.MAX_FLAT_MUL_ITER_ITEM_CNT:
			for i in a:
				for j in b:
					yield i, j
		else:
			copow_item = len(a) + len(b)
			for item in range(1, copow_item):
				start = max(0, item - len(b))
				end = min(len(a), item)
				for i in range(start, end):
					yield a[i], b[item - 1 - i]

	@staticmethod
	def _gen_remapped_pow_tuple_(pow_tuple: Tuple, maplist: List[int], remap_cnt: int) -> Tuple:
		"""Projects old low-dimensional power tuples onto the high-dimensional synchronized bus."""
		if not pow_tuple:
			return tuple()
		if maplist is None:
			# Identical mapping
			return pow_tuple
		pow_res = [0] * remap_cnt
		for i in range(0, len(pow_tuple)):
			pow_res[maplist[i]] = pow_tuple[i]
		return tuple(pow_res)

	@staticmethod
	def _mul_combine_pow_tuple_(pow1: Tuple, pow2: Tuple, map1: List[int], map2: List[int], map_cnt: int) -> Tuple:
		"""Collapses multidimensional vector fields into unified Kronecker index reflections."""
		repow1 = PolyMath._gen_remapped_pow_tuple_(pow1, map1, map_cnt)
		repow2 = PolyMath._gen_remapped_pow_tuple_(pow2, map2, map_cnt)
		if not repow1:
			return repow2
		elif not repow2:
			return repow1
		else:
			return tuple([a + b for a, b in zip(repow1, repow2)])

	@staticmethod
	def _remapped_pred_key_(m: List[int], n: int, inverted: bool, chk_like_terms = True):
		_map = m
		_n = n
		_inv = inverted
		_chk_lvl = chk_like_terms

		def generate_predication_key(term: List) -> Tuple:
			coeff, pow_tuple = term

			none_constterm = (1 if _inv else -1)*(-1 if pow_tuple else 0)
			extpow = PolyMath._gen_remapped_pow_tuple_(pow_tuple, _map, _n) if _map is not None else pow_tuple

			inverted_pow = tuple(-p for p in extpow) if _inv else extpow

			real_domain_level = coeff._get_real_level_() if _chk_lvl else 0

			return (none_constterm, inverted_pow, real_domain_level)
		return generate_predication_key

	@staticmethod
	def SortPolynomialTerms(term_list: List[List], maplist: List[int] = None, remap_cnt: int = None, chk_like_terms: bool = True) -> List[List]:
		"""
		SPECIFICATION - Hierarchical Predication Sorter:
		Orders polynomial terms into a rigid layout using a 3-tiered dominance key.
		Forces constant zero terms to automatically settle at the absolute tail of the vector array.
		"""
		return sorted(term_list, key=PolyMath._remapped_pred_key_(maplist, remap_cnt, True, chk_like_terms))

	class NilTermContainer:
		def __init__(self):
			self.nil_term=None

	class IterList:
		def __init__(self, poly: List[List], map: List[int], map_cnt: int, _pow: Tuple[int], leading_coeff):
			self.set_param(poly, map, map_cnt, _pow, leading_coeff)

		def set_param(self, poly: List[List], map: List[int], map_cnt: int, _pow: Tuple[int], leading_coeff) -> None:
			self.poly = poly
			self.map = map
			self.map_cnt = map_cnt
			self._pow = _pow
			self.leading_coeff = leading_coeff
			self.origin = (_pow is None and leading_coeff is None)
			self.index = -1

		def length(self):
			return len(self.poly)-self.index-1

		def __bool__(self):
			return len(self.poly) > self.index+1

		def __getitem__(self, i: int):
			return self.poly[self.index+1+i]

		def fetch(self) -> Tuple:
			self.index += 1
			if self.index >= len(self.poly):
				return None
			coeff, _pow = self.poly[self.index]
			if self.origin:
				_pow = PolyMath._gen_remapped_pow_tuple_(_pow, self.map, self.map_cnt)
			else:
				_pow = PolyMath._mul_combine_pow_tuple_(_pow, self._pow, self.map, None, self.map_cnt)
			return coeff if self.origin else coeff*self.leading_coeff, [1 if _pow else 0, _pow]

	"""
	UNIFORMED: Zero-termed Nil polynomial term list
	UNUNIFORMED: Empty term list
	For UNIFORMED case, the output is UNIFORMED;
	For UNUNIFORMED case, the output may not be UNIFORMED.
	"""
	@staticmethod
	def MergeTerms(poly1: PolyMath.IterList, poly2: PolyMath.IterList, add_sub: bool = True, **kwargs) -> List[List]:
		verify(poly1.origin or poly1.leading_coeff, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, poly1)
		verify(poly2.origin or poly2.leading_coeff, AlgebraError.PARAM_CONSISTENCY_CHECK_FAILED, poly2)

		res = []

		if poly1 and not poly1[0][0]:
			verify(poly1.length()==1, AlgebraError.RING_COMPUTE_FAILED, poly1.poly)
			while True:
				term2 = poly2.fetch()
				if term2 is not None:
					res.append([term2[0] if add_sub else -term2[0],term2[1][1]])
				else:
					return res
		if poly2 and not poly2[0][0]:
			verify(poly2.length()==1, AlgebraError.RING_COMPUTE_FAILED, poly2.poly)
			while True:
				term1 = poly1.fetch()
				if term1 is not None:
					res.append([term1[0],term1[1][1]])
				else:
					return res

		detained_nil_term = None
		container = kwargs.get("nilcontainer", None)
		term1 = poly1.fetch()

		while True:
			# Phase 1: handle term1
			if term1 is None:
				while True:
					term2 = poly2.fetch()
					if term2 is not None:
						if bool(term2[0]):
							res.append([term2[0] if add_sub else -term2[0],term2[1][1]])
					else:
						if not bool(res):
							if container is not None:
								# Update nil terms
								if container.nil_term is None:
									container.nil_term = detained_nil_term
								else:
									detained_nil_term = container.nil_term
							if detained_nil_term is not None:
								res = [[detained_nil_term,()]]
						return res
			else:
				while True:
					term2 = poly2.fetch()
					if term2 is None or term2[1] < term1[1]:
						res.append([term1[0],term1[1][1]])
						break
					elif term2[1] > term1[1]:
						if bool(term2[0]):
							res.append([term2[0] if add_sub else -term2[0],term2[1][1]])
					else: # if term2[1] == term1[1]:
						csum = term1[0]+term2[0] if add_sub else term1[0]-term2[0]
						if csum:
							res.append([csum, term1[1][1]])
						else:
							detained_nil_term = csum
						term2 = poly2.fetch()
						break

			# Phase 2: Symmetric phase for term2
			if term2 is None:
				while True:
					term1 = poly1.fetch()
					if term1 is not None:
						if bool(term1[0]):
							res.append([term1[0],term1[1][1]])
					else:
						if not bool(res):
							if container is not None:
								# Update nil terms
								if container.nil_term is None:
									container.nil_term = detained_nil_term
								else:
									detained_nil_term = container.nil_term
							if detained_nil_term is not None:
								res = [[detained_nil_term,()]]
						return res
			else:
				while True:
					term1 = poly1.fetch()
					if term1 is None or term1[1] < term2[1]:
						res.append([term2[0] if add_sub else -term2[0],term2[1][1]])
						break
					elif term1[1] > term2[1]:
						if bool(term1[0]):
							res.append([term1[0],term1[1][1]])
					else: # if term2[1] == term1[1]:
						csum = term1[0]+term2[0] if add_sub else term1[0]-term2[0]
						if csum:
							res.append([csum, term1[1][1]])
						else:
							detained_nil_term = csum
						term1 = poly1.fetch()
						break

	@staticmethod
	def CombineTerms(poly: List[List]) -> None:
		"""
		SPECIFICATION - Half-Open Interval Slice Assignment Pipeline:
		Collapses sequential identical exponents using an adaptive start-offset summation gate.
		Aggressively wipes out mathematical zeroes while ensuring zero-polynomial anchors.
		"""
		verify(bool(poly), AlgebraError.RING_COMPUTE_CHECK_FAILED, poly)
		l = len(poly)
		term = poly[0]
		start = 0
		end = 0
		i = 1
		detained_nil_term = None
		while True:
			# CRITICAL_PATH: Compare exponent tuples (term[1]) across the synchronized vector bus
			if i == l or term[1] != poly[i][1]:
				end = i
				# CRITICAL_PIPELINE: Execute pure algebraic sum over the outer Ring shells (t[0])
				# Utilizes the exact half-open interval slot [start+1 : end] and injects start=term[0]
				if end-start > 1:
					poly[start : end] = [[sum((poly[k][0] for k in range(start+1, end)), start = term[0]), term[1]]]
				eliminate = False

				# Check if the newly collapsed Ring shell coefficient evaluates to a mathematical zero
				if not poly[start][0]:
					if detained_nil_term is None:
						detained_nil_term = poly[start][0]
					# Atomic extraction: Delete the zero term placeholder from the contiguous memory block
					poly[start : start + 1] = []
					eliminate = True

				# Recalibrate the sliding window offsets based on the dynamic memory mutation footprint
				cut_len = end - start - (0 if eliminate else 1)
				i -= cut_len
				l -= cut_len

				if i == l:
					break
				start = i
				term = poly[i]
			i += 1
		if not poly:
			# INVARIANT_GUARD: Inject the Eternal Constant Zero Anchor if fully nullified
			verify(detained_nil_term is not None, AlgebraError.RING_COMPUTE_FAILED)
			poly.append([detained_nil_term, ()])

	@staticmethod
	def PreStream(termlst1: List[List], termlst2: List[List], varmap1: List[str], varmap2: List[str], sort_list: bool = True) -> Tuple:
		"""Aligns variable maps for two polynomials and optionally re-sorts terms under the unified bus."""
		vmap, map1, map2 = VarMgr.BuildVarMap(varmap1, varmap2)
		lv = len(vmap)
		remapped_terms1 = PolyMath.SortPolynomialTerms(termlst1, map1, lv, False) if sort_list else termlst1
		remapped_terms2 = PolyMath.SortPolynomialTerms(termlst2, map2, lv, False) if sort_list else termlst2
		return vmap, map1, map2, lv, remapped_terms1, remapped_terms2

	@staticmethod
	def MergingAddition(termlst1: List[List], termlst2: List[List], varmap1: List[str], varmap2: List[str], sort_list: bool = True) -> Tuple[List[List]]:
		"""Executes O(N + M) two-way merge addition over aligned polynomial term streams."""
		vmap, map1, map2, lv, remapped_terms1, remapped_terms2= PolyMath.PreStream(termlst1, termlst2, varmap1, varmap2, sort_list)
		iter1 = PolyMath.IterList(remapped_terms1, map1, lv, None, None)
		iter2 = PolyMath.IterList(remapped_terms2, map2, lv, None, None)
		return PolyMath.MergeTerms(iter1, iter2, True), vmap

	@staticmethod
	def MergingSubtraction(termlst1: List[List], termlst2: List[List], varmap1: List[str], varmap2: List[str], sort_list: bool = True) -> Tuple[List[List]]:
		"""Executes O(N + M) two-way merge subtraction over aligned polynomial term streams."""
		vmap, map1, map2, lv, remapped_terms1, remapped_terms2= PolyMath.PreStream(termlst1, termlst2, varmap1, varmap2, sort_list)
		iter1 = PolyMath.IterList(remapped_terms1, map1, lv, None, None)
		iter2 = PolyMath.IterList(remapped_terms2, map2, lv, None, None)
		return PolyMath.MergeTerms(iter1, iter2, False), vmap

	@staticmethod
	def StreamingMultiplication(termlst1: List[List], termlst2: List[List], varmap1: List[str], varmap2: List[str], sort_list: bool = True) -> Tuple[List[List], List[str], bool]:
		"""
		SPECIFICATION - Chunked Batching Stream Multiplexor:
		Executes high-density polynomial multiplication under a bounded intermediate buffer ceiling.
		Flushes sorted/combined half-products periodically to bound intermediate memory overhead.
		Decouples the final normalization pass back to PolyType constructor via the `combined` flag.
		"""
		vmap, map1, map2, lv, remapped_terms1, remapped_terms2 = PolyMath.PreStream(termlst1, termlst2, varmap1, varmap2, sort_list)

		res = []
		stream = res
		left_cnt = max(PolyMath.MAX_FLAT_MUL_ITER_ITEM_CNT, len(remapped_terms1), len(remapped_terms2))
		intercept_cnt = left_cnt * 2
		combined = 0

		# CRITICAL_PATH: Dual-vector serialization stream loop mapping Tx pipeline into Rx block buffer
		for i, j in PolyMath.IterExpandMul(remapped_terms1, remapped_terms2):
			combined = 0
			# PIPELINE_CORE: Unpack outer Ring shells and exponent tuples to execute scalar multiplication
			stream.append([i[0] * j[0], PolyMath._mul_combine_pow_tuple_(i[1], j[1], map1, map2, lv)])
			if len(stream) > intercept_cnt:
				is_shared = (res is stream)
				stream = PolyMath.SortPolynomialTerms(stream)
				PolyMath.CombineTerms(stream)
				if is_shared:
					res = stream
					combined = 1
				trunclen = max(0, len(stream) - left_cnt)
				if trunclen > 0:
					if res is stream:
						res = stream[0 : trunclen]
					else:
						res += stream[0 : trunclen]
					stream = stream[trunclen : ]

		if res is not stream:
			res += stream

		return res, vmap, combined

	@staticmethod
	def StreamingDivision(base_trait: TraitFlags, termlst1: List[List], termlst2: List[List], varmap1: List[str], varmap2: List[str], sort_list: bool = True) -> Tuple[List[List], List[List], List[str]]:
		"""
		Executes multivariate polynomial division with remainder over either a Field (DIVISION)
		or a Euclidean Domain (EUCLIDEAN) base ring, returning (quotient, remainder, unified_var_map).
		"""
		vmap, map1, map2, lv, remapped_terms1, remapped_terms2 = PolyMath.PreStream(termlst1, termlst2, varmap1, varmap2, sort_list)

		verify(bool(remapped_terms1), AlgebraError.RING_COMPUTE_CHECK_FAILED, remapped_terms1)
		if len(remapped_terms1) == 1 and not bool(remapped_terms1[0][0]):
			return [[remapped_terms1[0][0],()]], [[remapped_terms1[0][0],()]], vmap

		verify(base_trait & (TraitFlags.EUCLIDEAN | TraitFlags.DIVISION), AlgebraError.TRAIT_NOT_ALIGNED)
		# euc_trait = bool(base_trait & TraitFlags.EUCLIDEAN)
		div_trait = bool(base_trait & TraitFlags.DIVISION)
		verify(len(remapped_terms2) and bool(remapped_terms2[0][0]), AlgebraError.DIVIDE_BY_ZERO)
		lc_divisor, lc_pow = remapped_terms2[0][0], PolyMath._gen_remapped_pow_tuple_(remapped_terms2[0][1], map2, lv)

		detained_nil_term = None
		div_rem_lst = remapped_terms2[1:]
		remainder = PolyMath.IterList(remapped_terms1, map1, lv, None, None)
		collector = []
		quotient = []
		first_merge = True
		container = PolyMath.NilTermContainer()
		while True:
			leading_rem = remainder.fetch()
			if leading_rem is None:
				break
			lc_rem, [_, lc_rem_pow] = leading_rem
			if not bool(lc_rem):
				detained_nil_term = lc_rem
				continue
			brk = (lc_pow and not lc_rem_pow)
			quotient_pow = lc_rem_pow if not lc_pow or not lc_rem_pow else [a-b for a, b in zip(lc_rem_pow, lc_pow)]
			if brk or (quotient_pow and any(a<0 for a in quotient_pow)):
				collector.append([lc_rem, lc_rem_pow])
				continue
			quotient_pow = tuple(quotient_pow) if any(quotient_pow) else ()
			if div_trait:
				coeff_quo = lc_rem / lc_divisor
			else: # euc_trait
				coeff_quo, coeff_rem = lc_rem.__divmod__(lc_divisor)
				if bool(coeff_rem):
					collector.append([coeff_rem, lc_rem_pow])
				else:
					detained_nil_term = coeff_rem
			if bool(coeff_quo):
				quotient.append([coeff_quo, quotient_pow])
				if div_rem_lst or first_merge:
					divisor_rem = PolyMath.IterList(div_rem_lst, map2, lv, quotient_pow, coeff_quo)
					remainder = PolyMath.IterList(PolyMath.MergeTerms(remainder, divisor_rem, False, nilcontainer = container), None, None, None, None)
					first_merge = False
			else:
				detained_nil_term = coeff_quo

		if not quotient or not collector:
			if container.nil_term is not None:
				detained_nil_term = container.nil_term
			elif detained_nil_term is None:
				detained_nil_term = lc_divisor.zero()

		if not quotient:
			quotient = [[detained_nil_term,()]]
		if not collector:
			collector = [[detained_nil_term,()]]

		return quotient, collector, vmap
