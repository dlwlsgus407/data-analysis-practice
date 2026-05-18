def power(base,n):
    if n==0:
        return 1
    return base*power(base,n-1)
print("2의 10승:",power(2,10))