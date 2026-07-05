from loop_ring import checknum

def checkinput(str):
	try:
		int(str)
	except ValueError:
		return False
	m=int(str)
	if m<=2:
		return False
	return True

def get_polygon(k):
	l=[]
	res=[]
	i=0
	while True:
		base=2**(2**i)+1
		if base>k:
			break
		if checknum(base)[0]:
			l.append(base)
		i+=1
	for i in range(3,k+1):
		num=i
		while num%2==0:
			num=num//2
		for j in l:
			if num%j==0:
				num=num//j
		if num==1:
			res.append(i)
	return res

if __name__ == "__main__":
	str=input("Enter range:")
	if not checkinput(str):
		print(f"{str} is not a valid range number")
		quit()
	l=get_polygon(int(str))
	print(l)
