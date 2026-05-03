def secti(a, b):
    return a + b

def odecti(a, b):
    return a - b

def vynasob(a, b):
    return a * b

def vydel(a, b):
    if b == 0:
        return "Nelze dělit nulou"
    return a / b

print(secti(10, 5))
print(odecti(10, 5))
print(vynasob(10, 5))
print(vydel(10, 5))