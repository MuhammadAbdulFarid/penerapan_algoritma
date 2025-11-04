def knapsack_dengan_proses(weights, values, W):
    n = len(weights)
    
    # dp[i][w] menyimpan nilai maksimal untuk pertama i barang dengan kapasitas w
    # Baris i mewakili barang ke-i, Kolom w mewakili kapasitas w
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    
    print(f"--- Proses Pengisian Tabel DP untuk 0/1 Knapsack ---")
    print(f"Bobot Barang (weights): {weights}")
    print(f"Nilai Barang (values): {values}")
    print(f"Kapasitas Maksimal (W): {W}")
    print("-" * 50)
    
    # Header Tabel untuk tampilan awal
    header = ["i/w"] + [str(w) for w in range(W + 1)]
    print("{:<5} | {}".format(header[0], " | ".join(header[1:])))
    print("-" * 50)
    print("0/w | " + " | ".join(map(str, dp[0])))
    print("-" * 50)

    # Proses DP
    for i in range(1, n + 1):
        # Ambil Bobot dan Nilai Barang ke-(i-1)
        w_item = weights[i - 1]
        v_item = values[i - 1]
        
        print(f"\nBARANG KE-{i} (Bobot={w_item}, Nilai={v_item})")
        
        for w in range(1, W + 1):
            
            # KASUS 1: Barang saat ini (weights[i-1]) bisa dimasukkan ke dalam kapasitas w
            if w_item <= w:
                # Opsi A: TIDAK memilih barang ke-i (Nilai dari baris sebelumnya)
                nilai_tanpa = dp[i - 1][w]
                
                # Opsi B: MEMILIH barang ke-i (Nilai barang saat ini + Nilai maksimal sisa kapasitas)
                nilai_dengan = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                
                # Pilih nilai maksimal dari dua opsi
                dp[i][w] = max(nilai_tanpa, nilai_dengan)
                
                print(f" -> dp[{i}][{w}]: (Kapasitas CUKUP) max({nilai_tanpa} [Tanpa], {v_item} + dp[{i-1}][{w}-{w_item}] = {nilai_dengan} [Dengan]) = {dp[i][w]}")

            # KASUS 2: Barang saat ini TIDAK bisa dimasukkan ke dalam kapasitas w
            else:
                # Cukup ambil nilai dari baris sebelumnya
                dp[i][w] = dp[i - 1][w]
                
                print(f" -> dp[{i}][{w}]: (Kapasitas TIDAK CUKUP) Ambil nilai dp[{i-1}][{w}] = {dp[i][w]}")
        
        # Tampilkan baris dp setelah selesai diproses
        baris_sekarang = [f"{i}/w"] + list(map(str, dp[i]))
        print(f"\nArray dp (Baris {i} Selesai):")
        print("{:<5} | {}".format(baris_sekarang[0], " | ".join(baris_sekarang[1:])))

    print("\n" + "=" * 50)
    return dp[n][W]

# Contoh penggunaan
weights = [2, 3, 4, 5] # Bobot barang
values = [3, 4, 5, 6]  # Nilai barang
W = 5                  # Kapasitas tas

hasil_akhir = knapsack_dengan_proses(weights, values, W)
print(f"Nilai maksimal yang bisa dimasukkan ke dalam tas adalah: {hasil_akhir}")