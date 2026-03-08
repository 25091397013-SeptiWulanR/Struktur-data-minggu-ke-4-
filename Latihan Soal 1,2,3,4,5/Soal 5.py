"""
SOAL 5 — Inversions Counter
Data Structures & Algorithms - Chapter 5
"""

import random
import time


def countInversionsNaive(arr):
    """
    Brute force O(n²).
    Inversion: pasangan (i, j) di mana i < j tapi arr[i] > arr[j].
    Periksa semua kemungkinan pasangan.
    """
    count = 0
    n = len(arr)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                count += 1
    return count


def countInversionsSmart(arr):
    """
    Modifikasi Merge Sort O(n log n).
    Saat merge dua sub-array terurut: jika right[j] < left[i],
    maka right[j] lebih kecil dari SEMUA elemen tersisa di kiri
    → tambahkan (len(left) - i) inversion sekaligus.
    """
    def mergeAndCount(left, right):
        merged = []
        inversions = 0
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                inversions += len(left) - i   # semua left[i:] > right[j]
                j += 1
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, inversions

    def sortAndCount(arr):
        if len(arr) <= 1:
            return arr, 0
        mid = len(arr) // 2
        left,  inv_left  = sortAndCount(arr[:mid])
        right, inv_right = sortAndCount(arr[mid:])
        merged, inv_split = mergeAndCount(left, right)
        return merged, inv_left + inv_right + inv_split

    _, total = sortAndCount(list(arr))
    return total


# --- Pengujian kebenaran ---
print("=" * 60)
print("SOAL 5 — Inversions Counter")
print("=" * 60)

contoh = [3, 1, 2, 5, 4]
print(f"\nContoh arr = {contoh}")
print(f"  Naive  : {countInversionsNaive(contoh)} inversions")
print(f"  Smart  : {countInversionsSmart(contoh)} inversions")
print(f"  Sama   : {countInversionsNaive(contoh) == countInversionsSmart(contoh)}")

contoh2 = [5, 4, 3, 2, 1]   # fully reversed → 10 inversions
print(f"\nArr fully reversed {contoh2}")
print(f"  Naive  : {countInversionsNaive(contoh2)}")
print(f"  Smart  : {countInversionsSmart(contoh2)}")

contoh3 = [1, 2, 3, 4, 5]   # already sorted → 0 inversions
print(f"\nArr already sorted {contoh3}")
print(f"  Naive  : {countInversionsNaive(contoh3)}")
print(f"  Smart  : {countInversionsSmart(contoh3)}")

# --- Pengukuran waktu eksekusi ---
print(f"\n{'Ukuran':<10} {'Naive (ms)':>12} {'Smart (ms)':>12} {'Hasil Sama':>12}")
print("-" * 48)

for size in [1000, 5000, 10000]:
    random.seed(0)
    data = [random.randint(1, 10000) for _ in range(size)]

    t0 = time.time()
    res_naive = countInversionsNaive(data)
    t1 = time.time()
    res_smart = countInversionsSmart(data)
    t2 = time.time()

    naive_ms = (t1 - t0) * 1000
    smart_ms = (t2 - t1) * 1000

    print(f"{size:<10} {naive_ms:>11.2f} {smart_ms:>11.2f} "
          f"{'Ya' if res_naive == res_smart else 'TIDAK':>12}")

print("""
Penjelasan mengapa Merge Sort lebih cepat:
  - countInversionsNaive → O(n²): membandingkan SEMUA pasangan (i, j).
    Untuk n=10.000 ada ~50 juta perbandingan.

  - countInversionsSmart → O(n log n): saat merge dua sub-array terurut,
    ketika right[j] < left[i], kita langsung tahu bahwa right[j] membentuk
    inversion dengan SEMUA elemen tersisa di kiri (len(left) - i) sekaligus,
    tanpa loop tambahan. Untuk n=10.000 hanya ~130.000 operasi —
    ratusan kali lebih efisien.
""")
