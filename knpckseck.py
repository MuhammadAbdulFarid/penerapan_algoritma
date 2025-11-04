def knapsack(weights, values, W):
    n = len(weights)
    
    # dp[i][w] menyimpan nilai maksimal untuk pertama i barang dengan kapasitas w
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    
    # Proses DP
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                # Memilih barang atau tidak memilih barang
                dp[i][w] = max(dp[i - 1][w], dp[i - 1][w - weights[i - 1]] + values[i - 1])
            else:
                dp[i][w] = dp[i - 1][w]
    
    return dp[n][W]
# Contoh penggunaan
weights = [2, 3, 4, 5]  # Bobot barang
values = [3, 4, 5, 6]   # Nilai barang
W = 5                   # Kapasitas tas
print(f"Nilai maksimal yang bisa dimasukkan ke dalam tas adalah: {knapsack(weights, values, W)}")