import inspect
import os

class AlgebraVerifyFail(Exception):
	"""Exception thrown when a strict algebraic axiom or structural invariant is violated."""

	def __init__(self,stack,msg,code=-1,obj=None,obj2=None,file=None,line=None):
		super().__init__(msg)
		self.obj=obj
		self.obj2=obj2
		self.code=code
		self.file=file
		self.line=line
		# Captures the stack frame starting from the caller of the verify utility
		self.stack_snapshot=stack

	def __str__(self):
		base_msg = super().__str__()
		return f"{base_msg} (at {self.file}:{self.line})"

	def output_err_info(self,*args):
		"""Prints a user-defined message prefix followed by the formatted exception context."""
		for arg in args:
			print(arg,end="")
		print(f"{self}")

	def print_full_stack(self):
		"""Unrolls the captured mathematical execution trace to pinpoint where logic broke down."""
		if self.stack_snapshot is None or not self.stack_snapshot:
			print(f"No Calling Stack Info.")
			return
		print(f"\n--- Full Logic Trace for Error Code {self.code} ---")
		for frame in self.stack_snapshot:
			print(f"File: {frame.filename}, Line: {frame.lineno}, in {frame.function}")
			if frame.code_context:
				print(f"  > {frame.code_context[0].strip()}")

def verify(p,code=-1,obj=None,obj2=None):
	"""Asserts algebraic conditions. Raises AlgebraVerifyFail with frame-metadata upon failure."""
	if not p:
		ctx=inspect.stack()
		caller=ctx[1]
		filename=os.path.basename(caller.filename)
		lineno=caller.lineno
		objmsg=""
		if obj is not None:
			objmsg=f", object: {obj!r}"
			if obj2 is not None:
				objmsg+=f", object2: {obj2!r}"
		raise AlgebraVerifyFail(ctx[1:], f"Algebra Verify Failed! Code {code}{objmsg}", code, obj, obj2, filename, lineno)

if __name__ == "__main__":
	print("Doing verify test...")
	try:
		verify(0,-3,Exception())
	except AlgebraVerifyFail as e:
		e.output_err_info("Full Message: ")
		e.print_full_stack()
