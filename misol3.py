from functools import reduce

sozlar = ["Men", "Python", "o'rganyapman"]

natija = reduce(lambda x, y: x + " " + y, sozlar)

print(natija)