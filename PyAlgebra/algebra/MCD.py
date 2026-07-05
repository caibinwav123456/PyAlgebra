# =========================================================
# FILE: MCD.py
# =========================================================
def mcd(r1, r2):
	"""
	Computes the Greatest Common Divisor (GCD) using a generalized Euclidean algorithm.
	Why: Utilizes duck-typing polymorphism via the modulo operator (%) to seamlessly 
	support both Python's built-in integers and custom Euclidean ring wrapper elements 
	without requiring explicit type casting.
	"""
	t1, t2 = r1, r2
	w0 = None
	w1 = None
	while bool(t2):
		# Employs standard rolling Euclidean translation steps
		t1 = t1 % t2
		t1, t2 = t2, t1
		# Defensive check preventing infinite loop oscillations in higher symbolic domains
		if w1 is not None and w0 is not None:
			if w1 == t2 or -w1 == t2:
				break
		w1 = w0
		w0 = t2
	return t1
