def faktorial_iteratif(n):
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    return hasil

    
def main():
    while True:
        print("\n--- Program Hitung Faktorial ---")
        print("=====Nama: Rahmadi======")
        print(" =====NIM: 202410101086=====")    
        input_user = input("Masukkan nilai n (atau ketik 'q' untuk keluar): ")

        # Cek apakah pengguna ingin keluar
        if input_user.lower() == 'q':
            print("Terima kasih! Program selesai.")
            break

        # Validasi apakah input adalah angka
        try:
            n = int(input_user)
            if n < 0:
                print("Silakan masukkan angka positif.")
            else:
                print(f"Hasil {n}! (Iteratif): {faktorial_iteratif(n)}")
        except ValueError:
            print("Input tidak valid. Harap masukkan angka atau 'q'.")

# Menjalankan fungsi utama
if __name__ == "__main__":
    main()