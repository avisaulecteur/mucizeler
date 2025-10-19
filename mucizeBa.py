import random

# -------------------------
# ORİJİNAL ÜRETİM FONKSİYONLARI
# -------------------------
def ana_bulucu():
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    while True:
        random_number = random.choice(arr)
        if random_number == "0":
            return bulucu_ilk_sayi()

def bulucu_ilk_sayi():
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    birA = random.choice(arr)
    return birA, bulucu_ikinci_sayi(birA)

def bulucu_ikinci_sayi(birA):
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    sayar = 0
    ulasici = []
    while True:
        random_number2 = random.choice(arr)
        if random_number2 == "0" and sayar == 0:
            kontrol_sayi = random.choice(arr)
            if kontrol_sayi == "0":
                return "0"
            else:
                sayar += 1
                ulasici.append(kontrol_sayi)
                continue
        elif random_number2 == "0" and sayar != 0:
            birB = ulasici[sayar - 1]
            return birB
        else:
            sayar += 1
            ulasici.append(random_number2)

def print_first_n_digits(n):
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    raw_results = []
    used_numbers = set()

    attempts = 0
    while len(raw_results) < 5 and attempts < 200:
        result = ana_bulucu()
        attempts += 1
        if result:
            birA, birB = result
            if birA in used_numbers:
                continue
            if birB is not None and birB in used_numbers:
                continue
            available = [x for x in arr if x not in used_numbers]
            if birA not in available:
                continue
            if birB is not None and birB not in available:
                continue
            if len(raw_results) < 4:
                if birB is not None:
                    raw_results.append((birA, birB))
                    used_numbers.add(birA)
                    used_numbers.add(birB)
            else:
                raw_results.append((birA, None))
                used_numbers.add(birA)

    flat_raw_values = [item for tup in raw_results for item in tup if item is not None]
    raw_numbers = [str(int(float(x))) for x in flat_raw_values]

    sorted_results = []
    for val in arr:
        val_str = str(int(float(val)))
        if val_str in raw_numbers:
            sorted_results.append(val_str)

    merged_sorted = ''.join(sorted_results)
    return raw_numbers, sorted_results, merged_sorted


# -------------------------
# GRUPLAMA FONKSİYONU
# -------------------------
def group_and_find_positions(bir, iki, merged_sorted):
    n = len(iki)
    groups = [
        (0, n-1),   # 1-9
        (1, n-2),   # 2-8
        (2, n-3),   # 3-7
        (3, n-4),   # 4-6
        (4, 4)      # 5-5
    ]
    
    print("\n=== GRUPLANDIRMA: RAW -> SORTED -> MERGED ===\n")
    toplam_basamak = len(merged_sorted)
    temp_merged = merged_sorted

    for g_idx, (i1, i2) in enumerate(groups, 1):
        print(f"\nGrup {g_idx}:")
        for idx in [i1, i2]:
            if idx >= len(bir):  # 5-5 gibi tek ise sadece bir sayı var
                continue
            sayi = bir[idx]
            # sorted'daki pozisyon
            try:
                sorted_idx = iki.index(sayi) + 1
            except ValueError:
                sorted_idx = None
            # merged'da bütün sayı olarak pozisyon
            m_idx = temp_merged.find(sayi)
            if m_idx != -1:
                merged_idx = m_idx + 1
                temp_merged = temp_merged[:m_idx] + '_'*len(sayi) + temp_merged[m_idx+len(sayi):]
            else:
                merged_idx = None
            print(f"  Sayı: {sayi} | Sorted pozisyon: {sorted_idx} | Merged pozisyon: {merged_idx}")

    print(f"\nToplam basamak sayısı (merged_sorted): {toplam_basamak}")


# -------------------------
# ANA ÇALIŞMA BLOĞU
# -------------------------
while True:
    bir, iki, merged_sorted = print_first_n_digits(9)
    if len(bir) == 9 and len(set(bir)) == 9:
        print(f"Bir (raw): {bir}")
        print(f"İki (sorted): {iki}")
        print(f"Birleşik (merged): {merged_sorted}\n")
        break

group_and_find_positions(bir, iki, merged_sorted)
