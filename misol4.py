from functools import reduce

sozlar = ["olma", "tarvuz", "nok", "shaftoli", "banan"]

natija = reduce(lambda x, y: x if len(x) > len(y) else y, sozlar)

print(natija)