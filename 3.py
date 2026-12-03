def make_counter(start=0, step=1):
    a1 = start
    def next_value():
        nonlocal a1
        a1 += step
        return a1
    return next_value
a = make_counter()
print(a())  
print(a())  
print(a())  
b = make_counter(start=10, step=5)
print(b()) 
print(b())  
print(a())  
