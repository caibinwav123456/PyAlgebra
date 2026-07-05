# =========================================================
# FILE: WrapperEx.py
# =========================================================
from .RingType import EuclideanTrait, DivisionTrait
from .TraitFlags import TraitFlags
from .AlgebraicWrapper import AlgebraicWrapper
from abc import abstractmethod

class EuclideanWrapper(AlgebraicWrapper, EuclideanTrait):
	"""
	Abstract algebraic kernel specialized for expressions belonging to a Euclidean Domain.
	Why: Bridges core normalization pipelines with algebraic division-with-remainder traits, 
	enforcing characteristic constraints at the type level.
	"""
	def __init__(self):
		super().__init__()
		self.trait_flags|=TraitFlags.EUCLIDEAN

class DivisionWrapper(AlgebraicWrapper, DivisionTrait):
	"""
	Abstract algebraic kernel specialized for expressions belonging to a Division Ring or Field.
	Why: Bridges core normalization pipelines with exact division and multiplicative inverse traits.
	"""
	def __init__(self):
		super().__init__()
		self.trait_flags|=TraitFlags.DIVISION

class CompWrapper(AlgebraicWrapper):
	"""
	Abstract algebraic kernel specialized for higher-level expressions exhibiting a composite topology.
	Why: Bridges core pipelines with multi-component, multi-variable structural trait masks, 
	mandating iterable access to internal sub-nodes.
	"""
	def __init__(self):
		super().__init__()
		self.trait_flags|=TraitFlags.COMPOSITE

	@abstractmethod
	def __iter__(self):
		"""Mandates an iterator to traverse the internal topological DAG of the composite node."""
		pass

class EuclideanCompWrapper(EuclideanWrapper, CompWrapper):
	"""
	Abstract algebraic kernel hybridizing Euclidean domain behaviors with a composite topology.
	Why: Provides the mandatory base contract and C3 MRO resolution for polynomial ring cores (POLY).
	"""
	def __init__(self):
		super().__init__()

class DivisionCompWrapper(DivisionWrapper, CompWrapper):
	"""
	Abstract algebraic kernel hybridizing field-wise division traits with a composite topology.
	Why: Provides the mandatory base contract and C3 MRO resolution for rational function fraction cores (FRAC).
	"""
	def __init__(self):
		super().__init__()
