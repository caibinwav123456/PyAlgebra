# ==============================================================================
# FILE: CommStruct.py (Common structure for container templates, etc.)
# ==============================================================================

from collections import OrderedDict
from typing import TypeVar, Generic, Optional, Any

K = TypeVar('K')
V = TypeVar('V')

class IdentityLRUCache(Generic[K, V]):
	"""
	Generic, identity-based (`is` / pointer-level) LRU cache pool.
	Directly maps to C++ template: template <typename Key, typename Value> class IdentityLRUCache.

	Why:

	1. Pure Duck-Typing: Agnostic to concrete types; bypasses __hash__ and __eq__ completely.
	2. Safe Memory Anchoring: Strongly references `key` inside the entry tuple (key, value)
	   to permanently eliminate CPython's memory ID reuse / allocator aliasing hazards.
	3. Zero Circular Imports: Requires zero domain knowledge of Ring or AlgebraicWrapper.
	"""
	def __init__(self, capacity: int = 0):
		if capacity > 0:
			self.capacity = max(5, capacity)
		else:
			self.capacity = 0
		# Key: id(key) [int], Value: (strong_ref_key, cached_value)
		self._pool: OrderedDict[int, tuple[Any, Any]] = OrderedDict()
		self.hits = 0
		self.misses = 0

	def get(self, key: K, default: Optional[V] = None) -> Optional[V]:
		"""Executes an O(1) identity lookup using physical pointer matching (`is`)."""
		obj_id = id(key)
		entry = self._pool.get(obj_id)
		if entry is not None:
			# Verify pointer identity to protect against any theoretical address collisions
			if entry[0] is key:
				self._pool.move_to_end(obj_id)  # Mark as Most Recently Used (MRU)
				self.hits += 1
				return entry[1]
			else:
				del self._pool[obj_id]
		self.misses += 1
		return default

	def put(self, key: K, value: V) -> None:
		"""Inserts a key-value pair and enforces the strict LRU capacity ceiling."""
		obj_id = id(key)
		# Anchoring `key` inside the tuple guarantees its memory address cannot be recycled
		self._pool[obj_id] = (key, value)
		self._pool.move_to_end(obj_id)
		if self.capacity > 0 and len(self._pool) > self.capacity:
			# Evict the Least Recently Used (LRU) entry from the head
			self._pool.popitem(last=False)

	def clear(self) -> None:
		"""Flushes all entries and un-anchors all cached object references."""
		self._pool.clear()
		self.hits = 0
		self.misses = 0

	def __len__(self) -> int:
		return len(self._pool)

	def __contains__(self, key: K) -> bool:
		entry = self._pool.get(id(key))
		return entry is not None and entry[0] is key
