print("Program Fibonacci Rekursif")
print("== Rahmadi_5520105009 ==\n")

def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

n = int(input("Masukkan nilai n: "))
print("Fibonacci:", fibonacci(n))