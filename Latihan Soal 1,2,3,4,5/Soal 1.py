# ==============================================================
# SOAL 1 — Modified Binary Search: countOccurrences
# ==============================================================
print("=" * 60)
print("SOAL 1 — Modified Binary Search: countOccurrences")
print("=" * 60)

def countOccurrences(sortedList, target):
    """
    Menghitung berapa kali target muncul dalam sortedList.
    Menggunakan dua binary search untuk menemukan:
      - leftBound  : indeks pertama kemunculan target
      - rightBound : indeks terakhir kemunculan target
    Kompleksitas: O(log n)
    """
    def findLeft(arr, target):
        """Cari indeks paling kiri di mana target berada."""
        low, high, result = 0, len(arr) - 1, -1
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] == target:
                result = mid      # simpan kandidat, terus cari ke kiri
                high = mid - 1
            elif arr[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return result

    def findRight(arr, target):
        """Cari indeks paling kanan di mana target berada."""
        low, high, result = 0, len(arr) - 1, -1
        while low <= high:
            mid = (low + high) // 2
            if arr[mid] == target:
                result = mid      # simpan kandidat, terus cari ke kanan
                low = mid + 1
            elif arr[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return result

    left  = findLeft(sortedList, target)
    if left == -1:
        return 0          # target tidak ditemukan sama sekali
    right = findRight(sortedList, target)
    return right - left + 1


# --- Pengujian Soal 1 ---
list1 = [1, 2, 4, 4, 4, 4, 7, 9, 12]
print(f"\ncountOccurrences({list1}, 4) → {countOccurrences(list1, 4)}")   # expected: 4
print(f"countOccurrences({list1}, 5) → {countOccurrences(list1, 5)}")   # expected: 0
print(f"countOccurrences({list1}, 1) → {countOccurrences(list1, 1)}")   # expected: 1
print(f"countOccurrences({list1}, 9) → {countOccurrences(list1, 9)}")   # expected: 1

