# ==============================================================
# SOAL 2 — Bubble Sort dengan Analisis Langkah
# ==============================================================
print("\n" + "=" * 60)
print("SOAL 2 — Bubble Sort dengan Analisis Langkah")
print("=" * 60)

def bubbleSort(theSeq):
    """
    Modifikasi bubbleSort yang:
      - Mengembalikan tuple (sorted_list, total_comparisons, total_swaps, passes_used)
      - Mengimplementasikan early termination
      - Mencetak state array setelah setiap pass
    """
    seq = list(theSeq)          # salin agar list asli tidak berubah
    n = len(seq)
    total_comparisons = 0
    total_swaps = 0
    passes_used = 0

    for i in range(n - 1):
        swapped = False
        passes_used += 1

        for j in range(n - 1 - i):
            total_comparisons += 1
            if seq[j] > seq[j + 1]:
                seq[j], seq[j + 1] = seq[j + 1], seq[j]
                total_swaps += 1
                swapped = True

        print(f"  Pass {passes_used}: {seq}")

        # Early termination — tidak ada pertukaran berarti sudah terurut
        if not swapped:
            break

    return (seq, total_comparisons, total_swaps, passes_used)


# --- Pengujian Soal 2 ---
def uji_bubble(data):
    print(f"\nInput : {data}")
    result, comps, swaps, passes = bubbleSort(data)
    print(f"Output: {result}")
    print(f"  Total comparisons : {comps}")
    print(f"  Total swaps       : {swaps}")
    print(f"  Passes digunakan  : {passes}")

uji_bubble([5, 1, 4, 2, 8])
uji_bubble([1, 2, 3, 4, 5])

print("""
Penjelasan perbedaan jumlah pass:
  [5, 1, 4, 2, 8] → perlu beberapa pass karena banyak elemen yang
                    belum terurut, sehingga pertukaran terus terjadi.
  [1, 2, 3, 4, 5] → sudah terurut, pass pertama tidak menghasilkan
                    swap sama sekali → early termination langsung aktif
                    hanya butuh 1 pass untuk konfirmasi.
""")
