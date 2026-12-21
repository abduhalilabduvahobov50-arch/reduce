sonlar = [-2,3,-7,5]

def qollash(f, royxat):
    natija = []
    for son in royxat:
        natija.append(f(son))
    return natija

print(qollash(abs, sonlar))
