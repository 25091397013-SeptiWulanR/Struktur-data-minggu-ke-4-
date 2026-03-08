# ==============================================================
# SOAL 4 — Merge Tiga Sorted Lists
# ==============================================================
print("=" * 60)
print("SOAL 4 — Merge Tiga Sorted Lists")
print("=" * 60)

def mergeThreeSortedLists(listA, listB, listC):
    """
    Menggabungkan tiga sorted list menjadi satu sorted list dalam O(n).
    Menggunakan TIGA POINTER (i, j, k) dalam SATU PASS.
    Tidak memanggil fungsi merge dua list secara bertahap.

    Setiap iterasi: ambil nilai terdepan dari tiap pointer
    (gunakan inf jika list sudah habis), pilih yang terkecil,
    tambahkan ke result, lalu majukan pointer yang dipilih.
    """
    result = []
    i, j, k = 0, 0, 0
    lenA, lenB, lenC = len(listA), len(listB), len(listC)

    while i < lenA or j < lenB or k < lenC:
        a = listA[i] if i < lenA else float('inf')
        b = listB[j] if j < lenB else float('inf')
        c = listC[k] if k < lenC else float('inf')

        minimum = min(a, b, c)
        result.append(minimum)

        if minimum == a:
            i += 1
        elif minimum == b:
            j += 1
        else:
            k += 1

    return result


# --- Pengujian Soal 4 ---
A, B, C = [1, 5, 9], [2, 6, 10], [3, 4, 7]
print(f"\nlistA = {A}")
print(f"listB = {B}")
print(f"listC = {C}")
print(f"Hasil → {mergeThreeSortedLists(A, B, C)}")
# expected: [1, 2, 3, 4, 5, 6, 7, 9, 10]

A2, B2, C2 = [1, 4, 7], [2, 5, 8], [3, 6, 9]
print(f"\nlistA = {A2}, listB = {B2}, listC = {C2}")
print(f"Hasil → {mergeThreeSortedLists(A2, B2, C2)}")

A3, B3, C3 = [], [1, 3], [2]
print(f"\nlistA = {A3}, listB = {B3}, listC = {C3}")
print(f"Hasil → {mergeThreeSortedLists(A3, B3, C3)}")