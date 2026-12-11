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
	no_criterion = not hasattr(r1, "ok")
	while bool(t2) if no_criterion else not t2.ok:
		# Employs standard rolling Euclidean translation steps
		t1 = t1 % t2
		t1, t2 = t2, t1
		# Defensive check preventing infinite loop oscillations in higher symbolic domains
		if no_criterion:
			if w1 is not None and w0 is not None:
				if w1 == t2 or -w1 == t2:
					break
			w1 = w0
			w0 = t2
	return t1

def lcm(r1, r2):
	"""
	Computes the Least Common Multiple (LCM) using the mcd function defined above.
	Safely guards against division by zero when gcd(0, 0) == 0.
	"""
	cm = mcd(r1, r2)
	return r1 * r2 // cm if cm else r1
