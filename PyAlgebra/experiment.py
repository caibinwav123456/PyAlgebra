from algebra import *

try:
	verify(0, AlgebraError.BUILD_VMAP_FAILED, Exception("1"), Exception("2"))
except AlgebraVerifyFail as e:
	e.output_err_info("Full Message: ")
	e.print_full_stack()
