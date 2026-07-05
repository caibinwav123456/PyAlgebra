def half(a,m):
	for i in range(2,m):
		if (i**2)%m==a and i!=a:
			return i
	return 1

def genlist(s,m):
	l=[]
	base=1
	for i in range(1,m):
		l.append(base)
		base=(base*s)%m
	return l

def is_prime(m):
	for i in range(2,m):
		if i**2>m:
			return True
		if m%i==0:
			return False
	return True

import math
def checknum(str):
	try:
		int(str)
	except ValueError:
		r=(f"{str} is not a valid number.")
		return False,r
	m=int(str)
	if m<=2:
		r=(f"{m} is not a valid integer.")
		return False,r
	if not is_prime(m):
		r=(f"{m} is not a prime number.")
		return False,r
	if not math.log2(m-1).is_integer():
		r=(f"{m} is not a power of 2 plus 1.")
		return False,r
	return True,"Ok"

from collections import Counter
def verify(r,k):
	if len(r)!=k-1:
		return False
	counts=Counter(r)
	duplicates=[item for item,count in counts.items() if count!=1]
	if len(duplicates)>0:
		return False
	return True

def genring(k):
	s=1
	for i in range(0,int(math.log2(k-1))):
		s=half(s,k)
	l=genlist(s,k)
	l=genlist(min(l[1::2]),k)
	return l

if __name__ == "__main__":
	import json
	str=input("Enter base num:")
	v,r=checknum(str)
	if not v:
		print(r)
		quit()
	k=int(str)
	l=genring(k)
	if not verify(l,k):
		print("Result has not passed through verification.")
		quit()
	print(l)
	with open("loop_dump.json", "w") as f:
		json.dump(l, f)
