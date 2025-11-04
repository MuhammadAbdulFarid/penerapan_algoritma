def knapsack_dengan_proses_dan_barang(weights, values, W):
    n = len(weights)
    
    # 1. Inisialisasi Tabel DP
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    
    # --- PROSES PENGISIAN TABEL DP (Seperti sebelumnya) ---
    print("--- Proses Pengisian Tabel DP (0/1 Knapsack) ---")
    
    # Proses DP
    for i in range(1, n + 1):
        w_item = weights[i - 1]
        v_item = values[i - 1]
        
        for w in range(1, W + 1):
            if w_item <= w:
                nilai_tanpa = dp[i - 1][w]
                nilai_dengan = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                dp[i][w] = max(nilai_tanpa, nilai_dengan)
            else:
                dp[i][w] = dp[i - 1][w]

    # --- TAMPILAN TABEL DP AKHIR ---
    print("\nTABEL DP AKHIR:")
    header = ["i/w"] + [str(w) for w in range(W + 1)]
    print("{:<5} | {}".format(header[0], " | ".join(header[1:])))
    print("-" * (5 + 2 * (W + 1)))
    for i in range(n + 1):
        baris_sekarang = [f"{i}"] + list(map(str, dp[i]))
        print("{:<5} | {}".format(baris_sekarang[0], " | ".join(baris_sekarang[1:])))
    print("-" * 50)


    # 2. PENELUSURAN KEMBALI (TRACING BACK)
    
    barang_terpilih = []
    i = n       # Mulai dari barang terakhir
    w = W       # Mulai dari kapasitas maksimal
    
    print("\n--- Penelusuran Kembali (Tracing Back) ---")
    
    while i > 0 and w > 0:
        # Cek apakah nilai di dp[i][w] berasal dari baris atasnya (dp[i-1][w])
        if dp[i][w] == dp[i - 1][w]:
            # Keputusan: BARANG KE-i (dengan bobot weights[i-1]) TIDAK DIPILIH
            print(f"[{i}][{w}] = [{i-1}][{w}] ({dp[i][w]}): Barang ke-{i} (Bobot {weights[i-1]}, Nilai {values[i-1]}) TIDAK DIPILIH.")
            i -= 1 # Pindah ke baris (barang) sebelumnya
        else:
            # Keputusan: BARANG KE-i DIPILIH
            # Nilai pasti berasal dari: dp[i - 1][w - weights[i - 1]] + values[i - 1]
            barang_terpilih.append({
                "Barang": i, 
                "Bobot": weights[i-1], 
                "Nilai": values[i-1]
            })
            print(f"[{i}][{w}] = {values[i-1]} + [{i-1}][{w - weights[i-1]}] ({dp[i][w]}): Barang ke-{i} (Bobot {weights[i-1]}, Nilai {values[i-1]}) DIPILIH.")
            
            # Kurangi kapasitas dan pindah ke baris (barang) sebelumnya
            w -= weights[i - 1]
            i -= 1

    # 3. Tampilkan Hasil
    barang_terpilih.reverse() # Urutkan dari barang pertama
    
    print("\n--- BARANG YANG DIMASUKKAN KE DALAM TAS ---")
    if barang_terpilih:
        total_bobot = sum(item['Bobot'] for item in barang_terpilih)
        for item in barang_terpilih:
            print(f"- Barang ke-{item['Barang']} (Bobot: {item['Bobot']}, Nilai: {item['Nilai']})")
        print(f"\nTotal Bobot: {total_bobot} (dari Kapasitas Maksimal {W})")
    else:
        print("Tidak ada barang yang dimasukkan.")

    return dp[n][W]

# Contoh penggunaan
weights = [2, 3, 4, 5] # Bobot barang
values = [3, 4, 5, 6]  # Nilai barang
W = 5                  # Kapasitas tas

hasil_akhir = knapsack_dengan_proses_dan_barang(weights, values, W)
print(f"\n✅ Nilai maksimal yang bisa dimasukkan ke dalam tas adalah: {hasil_akhir}")