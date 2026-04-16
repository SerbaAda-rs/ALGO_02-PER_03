print("Program Fibonacci Rekursif")
print("== Rahmadi_5520105009 ==\n")

# Fungsi Fibonacci Rekursif
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

# Fungsi Faktorial Rekursif + Trace Recursion
def faktorial_trace(n):
    print(f"faktorial({n}) dipanggil")
    
    if n == 0:
        print("return 1")
        return 1
    else:
        hasil = n * faktorial_trace(n - 1)
        print(f"return {n} * faktorial({n-1}) = {hasil}")
        return hasil

# Input dengan validasi
n = int(input("Masukkan nilai n: "))

while n < 0:
    print("Input tidak boleh negatif!")
    n = int(input("Masukkan nilai n lagi: "))

# Output Fibonacci
print("\nFibonacci:", fibonacci(n))

# Output Faktorial + Trace
print("\nTrace Faktorial Rekursif:")
print("Hasil Faktorial:", faktorial_trace(n))