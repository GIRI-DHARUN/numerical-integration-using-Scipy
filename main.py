from scipy import integrate

def f(x):
    return x**2

int,error = integrate.quad(f, 0, 2)

print(int)
#print(error)