# FIBONACCI SERIES.
n = int(input("howmany terms?"))
a,b = 0,1
for i in range(n):
    print(a, end = "")
    a,b = b,a+b