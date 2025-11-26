def add_one(num):
    print(f"num inside function{num}")
    num+=1
    print(f"function inside after add 1{num}")

var=1
print(f"var before calling {var}")
add_one(var)
print f"var after calling{var}"