print("== PROGRAM REKURSIF ==")
print("== Rahmadi_5520105009 ==\n")

def faktorial_rekursif(n):
    if n == 0:
        return 1
    else:
        return n * faktorial_rekursif(n - 1)

# Input angka
n = int(input("Masukkan angka n: "))

# Output hasil
print("Hasil (Rekursif):", faktorial_rekursif(n))