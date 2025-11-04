def fibonacci_dengan_proses(n):
    print(f"--- Menghitung Fibonacci ke-{n} (Menggunakan Dynamic Programming) ---")

    # Membuat array untuk menyimpan hasil perhitungan sebelumnya
    dp = [0] * (n + 1)
    print(f"Langkah 0: Inisialisasi array dp dengan ukuran {n+1}: {dp}")

    # Kasus dasar
    if n >= 0:
        dp[0] = 0
    if n >= 1:
        dp[1] = 1
    print(f"Langkah 1: Menetapkan Kasus Dasar: dp[0]={dp[0]}, dp[1]={dp[1]}. dp saat ini: {dp[:min(2, n + 1)]}...")

    # Mengisi array dp dengan hasil perhitungan fibonacci
    for i in range(2, n + 1):
        # Hitung nilai baru
        nilai_baru = dp[i - 1] + dp[i - 2]
        dp[i] = nilai_baru

        # Tampilkan proses perhitungan
        print(f"Langkah {i}: Hitung dp[{i}] = dp[{i-1}] ({dp[i-1]}) + dp[{i-2}] ({dp[i-2]}) = {nilai_baru}. dp saat ini: {dp[:i+1]}...")

    print("--- Proses Selesai ---")
    return dp[n]

# Contoh penggunaan
n = 10
hasil = fibonacci_dengan_proses(n)
print(f"\n✅ Hasil akhir: Fibonacci ke-{n} adalah: {hasil}")