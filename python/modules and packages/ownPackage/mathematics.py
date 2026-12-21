def add(a,b):
    return a+b

def substract(a,b):
    if a>b:
        return a-b
    else:
        return b-a

def mult(a,b):
    return a*b

def div(a,b):
    if b==0:
        return "enter a valid value"
    else:
        return a/b