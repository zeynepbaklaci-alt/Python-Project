import math
from math import e

def relu(x):
    """Calcula el resultado de la funcion matematica ReLu."""
    return max(0, x)

print("relu(0) =",relu(0))
print("relu(10) =",relu(10))
print("relu(-10) =",relu(-10))
#####################################

print("e =",e)

def sigmoid(x):
    """Calcula el resultado de la funcion sigmoid."""
    return 1 / (1 + e**(-x))

print("sigmoid(0) =",sigmoid(0))
print("sigmoid(-2.5) =",sigmoid(-2.5))
print("sigmoid(5) =",sigmoid(5))
print("sigmoid(0) =",sigmoid(0))

####################################

def sinh(x):
    """Calcula el resultado de la funcion sinh."""
    return  (e**x - e**(-x))/ 2
def cosh(x):
    """Calcula el resultado de la funcion cos."""
    return (e**x + e**(-x) )/ 2
def tanh(x):
    """Calcula el resultado de la funcion tan."""
    return sinh(x) / cosh(x)

print("tanh(0) =",tanh(0))
print("tanh(-10) =",tanh(-10))
