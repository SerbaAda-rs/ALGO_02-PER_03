print("===PROGRAM DERET PENJUMLAHAN ====")
print("== Rahmadi_5520105009 ==\n")

def jumlah(n):
    if n == 1:  #BASE CASE
        return 1
    else:       #RECURSIVE CASE
        return n + jumlah(n - 1)

n = int(input("Masukkan nilai n: "))
print("Jumlah 1 sampai", n, "=", jumlah(n))


n = int(input("Masukkan nilai n: "))
print("Hasil penjumlahan: ", jumlah(n))

#PROGRAM EKSPONENSIAL 

print("\n===PROGRAM EKSPONENSIAL ====")
print("== Rahmadi_5520105009 ==\n")

def pangkat(a, n):
    if n == 0: #BASE CASE
        return 1
    else:       #RECURSIVE CASE
        return a * pangkat(a, n - 1)
  

#contoh penggunaan
a = int(input("Masukkan nilai a: "))
n = int(input("Masukkan nilai n: "))
print("Hasil pangkat:", pangkat(a, n))