import math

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

def mocnina(a, n):
    return a ** n

def odmocnina(a):
    if a < 0:
        return "Nelze spočítat odmocninu ze záporného čísla"
    return math.sqrt(a)

print(secti(10, 5))
print(odecti(10, 5))
print(vynasob(10, 5))
print(vydel(10, 5))
print(mocnina(2, 3))
print(odmocnina(16))