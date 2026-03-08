# ==============================================================
# SOAL 3 — Hybrid Sort
# ==============================================================
print("=" * 60)
print("SOAL 3 — Hybrid Sort")
print("=" * 60)

def insertionSortCount(seq):
    """Insertion sort yang mengembalikan (sorted_list, comparisons, swaps)."""
    arr = list(seq)
    comps, swaps = 0, 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comps += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                swaps += 1
                j -= 1
            else:
                break
        arr[j + 1] = key
    return arr, comps, swaps

def selectionSortCount(seq):
    """Selection sort yang mengembalikan (sorted_list, comparisons, swaps)."""
    arr = list(seq)
    n = len(arr)
    comps, swaps = 0, 0
    for i in range(n - 1):
        min_idx = i
        for j in range(i + 1, n):
            comps += 1
            if arr[j] < arr[min_idx]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1
    return arr, comps, swaps

def hybridSort(theSeq, threshold=10):
    """
    Menggunakan insertion sort jika len(sub-array) <= threshold,
    selection sort jika lebih besar.
    Mengembalikan (sorted_list, total_ops) di mana total_ops = comps + swaps.
    """
    arr = list(theSeq)
    total_comps, total_swaps = 0, 0

    # Gunakan insertion sort untuk blok kecil (divide array ke blok threshold)
    n = len(arr)
    for start in range(0, n, threshold):
        end = min(start + threshold, n)
        sub = arr[start:end]
        if len(sub) <= threshold:
            sorted_sub, c, s = insertionSortCount(sub)
        else:
            sorted_sub, c, s = selectionSortCount(sub)
        arr[start:end] = sorted_sub
        total_comps += c
        total_swaps += s

    # Merge blok-blok yang sudah terurut (selection sort untuk sisa)
    # Untuk simplisitas, lakukan final selection sort pada seluruh array
    # yang sudah hampir terurut (blok sudah terurut, tinggal gabungkan)
    final, c2, s2 = selectionSortCount(arr)
    total_comps += c2
    total_swaps += s2

    return final, total_comps + total_swaps


# --- Pengujian Soal 3 ---
print(f"\n{'Ukuran':<10} {'Hybrid':>12} {'Pure Insertion':>16} {'Pure Selection':>16}")
print("-" * 56)

import random
for size in [50, 100, 500]:
    random.seed(42)
    data = [random.randint(1, 1000) for _ in range(size)]

    _, hybrid_ops   = hybridSort(data, threshold=10)
    _, ins_comps, ins_swaps = insertionSortCount(data)
    _, sel_comps, sel_swaps = selectionSortCount(data)

    ins_ops = ins_comps + ins_swaps
    sel_ops = sel_comps + sel_swaps

    print(f"{size:<10} {hybrid_ops:>12,} {ins_ops:>16,} {sel_ops:>16,}")

print("\n(Nilai = total comparisons + swaps)")