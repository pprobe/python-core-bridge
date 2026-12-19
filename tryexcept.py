try:
	with open("catatan.txt", "r") as f:
		print(f.read())
except FileNotFoundError:
	print("file tidak ada")
