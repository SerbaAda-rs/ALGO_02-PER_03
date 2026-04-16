print("Program Faktorial Iteratif")
print("== Rahmadi_5520105009 ==\n")

def faktorial_iteratif(n):
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil

n = int(input("Masukkan nilai n: "))
print("Hasil (Iteratif):", faktorial_iteratif(n))

#Program ini menghitung faktorial secara iteratif menggunakan perulangan for, yaitu dengan mengalikan angka dari 1 sampai n secara bertahap hingga diperoleh hasil faktorial.