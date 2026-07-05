# =========================================================
# FILE: TypeFactory.py
# =========================================================
from __future__ import annotations
from typing import TYPE_CHECKING
import importlib
from .DomainLevel import DomainLevel, MAX_DOMAIN_LEVEL

if TYPE_CHECKING:
	from .AlgebraicWrapper import AlgebraicWrapper

class TypeFactory:
	"""
	High-performance class factory utilizing a lazy-loading Virtual Page Fault mechanism.
	Why: Maintains a flat Look-up Table (LUT) to store meta-class constructors. This 
	achieves O(1) instantiation performance while completely eliminating Circular Dependency 
	deadlocks during Python's module initialization phase.

	[C++ Migration Note]: In a multi-threaded C++ environment, the _LUT array must be 
	populated using std::call_once or atomic Compare-and-Swap (CAS) to ensure thread-safe 
	lazy initialization without locking overhead.
	"""
	# Fixed-size pointer array mapping directly to domain enumeration offsets
	_LUT: list[type[AlgebraicWrapper] | None] = [None] * (MAX_DOMAIN_LEVEL.value + 1)

	# Static routing map representing the exact module paths inside the package
	_MODULE_MAP = {
		DomainLevel.NIL: ".NilType",
		DomainLevel.INT: ".IntType",
		DomainLevel.RAT: ".RatType",
		DomainLevel.CPLX: ".RatCplxType",
		DomainLevel.POLY: ".PolyType",
		DomainLevel.FRAC: ".PolyFracType"
	}

	@classmethod
	def register(cls, domain: DomainLevel, target_class):
		"""
		Mounts a concrete AlgebraicWrapper class pointer onto its designated vtable slot.
		Why: Allows concrete modules to self-register upon load, adhering to the 
		Open-Closed Principle (OCP).
		"""
		cls._LUT[domain.value] = target_class

	@classmethod
	def create(cls, domain: DomainLevel, *args, **kwargs):
		"""
		Resolves and instantiates an algebraic element at a specified tower tier.
		Why: Intercepts null vtable entries to dynamically link (dlopen) hidden modules 
		on demand, acting as a software-level Page Fault handler.
		"""
		if cls._LUT[domain.value] is None:
			module_name = cls._MODULE_MAP.get(domain)
			if module_name:
				# Executes a runtime dynamic link operation using the active relative package context
				importlib.import_module(module_name, __package__)

		target_cls = cls._LUT[domain.value]
		if target_cls is None:
			raise KeyError(f"Failed to dynamically link domain '{domain.name}'.")
		return target_cls(*args, **kwargs)
