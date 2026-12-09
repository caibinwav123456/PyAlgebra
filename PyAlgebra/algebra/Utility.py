# =========================================================
# FILE: Utility.py
# =========================================================
import inspect
import os
from enum import IntEnum, auto

class DebugLevel(IntEnum):
	NODEBUG       = 0
	DEBUG_REPORT  = auto()
	DEBUG_VERBOSE = auto()
	DEBUG_FULL    = auto()

class WarningLevel(IntEnum):
	INFO    = 0
	WARNING = auto()
	ALERT   = auto()
	FATAL   = auto()

TRACE_STRINGS = [
	"Info",
	"Warning",
	"Alert",
	"Fatal"
]

class RuntimeConfig:
	DEBUG_LEVEL = DebugLevel.DEBUG_REPORT
	DEBUG_CRITICAL = False
	WARNING_LEVEL = WarningLevel.WARNING

def SetDebugLevel(level: DebugLevel, critical: bool = False):
	RuntimeConfig.DEBUG_LEVEL = level
	RuntimeConfig.DEBUG_CRITICAL = critical

def SetWarningLevel(level: WarningLevel):
	RuntimeConfig.WARNING_LEVEL = level

def TRACE_LOG(level: WarningLevel, msg: str):
	"""Injects diagnostic telemetry into the execution pipeline without halting the thread."""
	if RuntimeConfig.DEBUG_LEVEL >= DebugLevel.DEBUG_REPORT and RuntimeConfig.WARNING_LEVEL <= level:
		frame_info = inspect.stack()[1]
		file_name = frame_info.filename # __FILE__
		line_number = frame_info.lineno # __LINE__
		print(f"{TRACE_STRINGS[level]}: {msg} file: {file_name} line: {line_number}")

class AlgebraVerifyFail(Exception):
	"""
	Exception thrown when a strict algebraic axiom or structural invariant is violated.
	Why: Acts as a hard fail-safe to prevent corrupted mathematical states from propagating 
	through the DAG. Captures the exact stack frame to pinpoint topological misalignments.
	"""
	def __init__(self, stack, msg, code=-1, obj=None, obj2=None, file=None, line=None):
		super().__init__(msg)
		self.obj = obj
		self.obj2 = obj2
		self.code = code
		self.file = file
		self.line = line
		# Captures the stack frame starting from the caller of the verify utility
		self.stack_snapshot = stack

	def __str__(self):
		base_msg = super().__str__()
		return f"{base_msg} (at {self.file}:{self.line})"

	def output_err_info(self, *args):
		"""Prints a user-defined message prefix followed by the formatted exception context."""
		for arg in args:
			print(arg, end="")
		print(f"{self}")

	def print_full_stack(self):
		"""
		Unrolls the captured mathematical execution trace.
		Why: Pinpoints exactly where the Deterministic Finite Automaton (DFA) logic 
		broke down during deep recursive AST evaluations.
		"""
		if self.stack_snapshot is None or not self.stack_snapshot:
			print(f"No Calling Stack Info.")
			return
		print(f"\n--- Full Logic Trace for Error {self.code} ---")
		for frame in self.stack_snapshot:
			print(f"File: {frame.filename}, Line: {frame.lineno}, in {frame.function}")
			if frame.code_context:
				print(f"  > {frame.code_context[0].strip()}")

def verify(p, code=-1, obj=None, obj2=None):
	"""
	Asserts algebraic conditions and structural invariants.
	Why: Enforces Design-by-Contract (DbC). Raises AlgebraVerifyFail with frame-metadata 
	upon failure, ensuring that invalid memory states or domain conflicts crash early.
	"""
	if not p:
		ctx = inspect.stack()
		caller = ctx[1]
		filename = os.path.basename(caller.filename)
		lineno = caller.lineno
		objmsg = ""
		if obj is not None:
			objmsg = f", object: {obj!r}"
			if obj2 is not None:
				objmsg += f", object2: {obj2!r}"
		raise AlgebraVerifyFail(ctx[1:], f"Algebra Verify Failed! {code}{objmsg}", code, obj, obj2, filename, lineno)

if __name__ == "__main__":
	print("Displaying DebugLevel Enums...")
	print(f"NODEBUG: {DebugLevel.NODEBUG.value}")
	print(f"DEBUG_REPORT: {DebugLevel.DEBUG_REPORT.value}")
	print(f"DEBUG_VERBOSE: {DebugLevel.DEBUG_VERBOSE.value}")
	print(f"DEBUG_FULL: {DebugLevel.DEBUG_FULL.value}")
	print("Displaying WarningLevel Enums...")
	print(f"INFO: {WarningLevel.INFO.value}")
	print(f"WARNING: {WarningLevel.WARNING.value}")
	print(f"ALERT: {WarningLevel.ALERT.value}")
	print(f"FATAL: {WarningLevel.FATAL.value}")
	print("Doing verify test...")
	try:
		verify(0, -3, Exception())
	except AlgebraVerifyFail as e:
		e.output_err_info("Full Message: ")
		e.print_full_stack()
