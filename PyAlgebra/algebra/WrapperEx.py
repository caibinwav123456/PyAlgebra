from .RingType import EuclideanTrait, DivisionTrait
from .TraitFlags import TraitFlags
from .AlgebraicWrapper import AlgebraicWrapper
from abc import abstractmethod

class EuclideanWrapper(AlgebraicWrapper, EuclideanTrait):
	"""
	Abstract algebraic kernel specialized for expressions belonging to a Euclidean Domain.
	Bridges core normalization pipelines with algebraic division-with-remainder traits.
	"""
	def __init__(self):
		# Enforces root setup without passing arguments to object.__init__
		super().__init__()
		self.trait_flags|=TraitFlags.EUCLIDEAN

class DivisionWrapper(AlgebraicWrapper, DivisionTrait):
	"""
	Abstract algebraic kernel specialized for expressions belonging to a Division Ring or Field.
	Bridges core normalization pipelines with exact division and multiplicative inverse traits.
	"""
	def __init__(self):
		# Enforces root setup without passing arguments to object.__init__
		super().__init__()
		self.trait_flags|=TraitFlags.DIVISION

class CompWrapper(AlgebraicWrapper):
	"""
	Abstract algebraic kernel specialized for higher-level expressions exhibiting a composite topology.
	Bridges core pipelines with multi-component, multi-variable structural trait masks.
	"""
	def __init__(self):
		# Enforces root setup without passing arguments to object.__init__
		super().__init__()
		self.trait_flags|=TraitFlags.COMPOSITE

	@abstractmethod
	def __iter__(self):
		pass

class EuclideanCompWrapper(EuclideanWrapper,CompWrapper):
	"""
	Abstract algebraic kernel hybridizing Euclidean domain behaviors with a composite multi-component topology.
	Provides the mandatory base contract for polynomial ring core nodes (POLY).
	"""
	def __init__(self):
		# Enforces root setup without passing arguments to object.__init__
		super().__init__()

class DivisionCompWrapper(DivisionWrapper,CompWrapper):
	"""
	Abstract algebraic kernel hybridizing field-wise division traits with a composite multi-component topology.
	Provides the mandatory base contract for rational function fraction cores (FRAC).
	"""
	def __init__(self):
		# Enforces root setup without passing arguments to object.__init__
		super().__init__()
