import random
import numpy as np
from datetime import datetime
import time

# Programın başlangıç zamanını kaydet
start_time = time.time()
sayac = 0

def rastgele_sayi_sirala():
    sayilar = list(range(1, 10))
    random.shuffle(sayilar)
    return sayilar

def check_position_intersection(positions):     
    asc_order = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    desc_order = [9, 8, 7, 6, 5, 4, 3, 2, 1]
    intersections = []
    for i, pos in enumerate(positions):
        if pos == asc_order[i] or pos == desc_order[i]:
            intersections.append(pos)
    if len(intersections) == 1:
        return intersections[0]
    return None

n = 9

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

def transform_number(number, user_input, transformations):
    original = number
    if number == "0":
        result = f"{user_input}{user_input}"
        transformations.append((original, result))
        return result, True
    elif number == "10":
        result = f"{10}{user_input}"
        transformations.append((original, result))
        return result, True
    elif number in ["2", "8", "1", "9", "7", "3"]:
        result = f"{user_input}{number}"
        transformations.append((original, result))
        return result, True
    return number, False

def print_first_n_digits(user_input, n):
    arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    results = []    
    transformations = []
    raw_results = []
    both_transformed_indices = []
    for i in range(5):
        result = ana_bulucu()
        if result:
            if i < 4:
                raw_results.append((result[0], result[1]))
                birA_transformed, birA_transformed_flag = transform_number(result[0], user_input, transformations)
                birB_transformed, birB_transformed_flag = transform_number(result[1], user_input, transformations)
                results.append((birA_transformed, birB_transformed))
                if birA_transformed_flag and birB_transformed_flag:
                    both_transformed_indices.append(i + 1)
            else:
                raw_results.append((result[0], None))
                birA_transformed, birA_transformed_flag = transform_number(result[0], user_input, transformations)
                results.append((birA_transformed, None))
                if birA_transformed_flag:
                    both_transformed_indices.append(i + 1)
    flat_results = [item for tup in results for item in tup if item is not None]
    first_n_elements = flat_results[:n]
    flat_raw_values = [item for tup in raw_results for item in tup if item is not None]
    raw_numbers = []
    for element in flat_raw_values:
        try:
            raw_numbers.append(float(element))
        except ValueError:
            raw_numbers.append(float(element[0]))
    toplam_raw = sum(raw_numbers)
    raw_yuzdeler = [(sayi / toplam_raw) * 100 if toplam_raw > 0 else 0.0 for sayi in raw_numbers]
    return first_n_elements, transformations, raw_results, results, raw_yuzdeler

def format_refere_number(num):
    num = round(num, 2)
    birler = int(num) % 10
    onda_birler = int((num * 10) % 10)
    yuzde_birler = int((num * 100) % 10)
    return f"{birler}.{onda_birler}{yuzde_birler}"

def count_digits_in_refere_sorted(refere_sorted):
    digit_counts = {str(i): 0 for i in range(10)}
    for num in refere_sorted:
        num_str = format_refere_number(num)
        digits = num_str.replace(".", "")
        for digit in digits:
            digit_counts[digit] += 1
    return digit_counts

def hesapla_yuzde(oranlar):
    oranlar = np.array([float(oran) for oran in oranlar])
    ters_oranlar = np.array([0.0 if oran == 0 else 1.0 / oran for oran in oranlar])
    if ters_oranlar.sum() > 0:
        yuzdeler = (ters_oranlar / ters_oranlar.sum()) * 100
    else:
        yuzdeler = np.array([100.0 / len(oranlar) if oran != 0 else 0.0 for oran in oranlar])
    return yuzdeler

def create_referelik(sorted_raw_numbers):
    referelik_digits = []
    digit_sources = []
    for num in sorted_raw_numbers:
        num_str = str(int(num)) if num == int(num) else str(num)
        if num_str == "0":
            continue
        elif num_str == "10":
            referelik_digits.append("1")
            digit_sources.append(("10", len(referelik_digits) - 1))
        else:
            for digit in num_str:
                referelik_digits.append(digit)
                digit_sources.append((num_str, len(referelik_digits) - 1))
    referelik = "".join(referelik_digits)
    return referelik, digit_sources

def check_referelik_positions(referelik, raw_numbers, digit_sources):
    asc_pattern = "123456789" * 2
    desc_pattern = "987654321" * 2
    matches = []
    double_digit_numbers = ["16", "84", "93", "99", "75"]
    processed_numbers = set()
    processed_positions = set()

    for i, digit in enumerate(referelik):
        source_num, _ = digit_sources[i]
        asc_forward_pos = (i % 9) + 1
        asc_backward_pos = (len(referelik) - 1 - i) % 9 + 1
        desc_forward_pos = 10 - ((i % 9) + 1)
        desc_backward_pos = 10 - ((len(referelik) - 1 - i) % 9 + 1)

        for j, raw_num in enumerate(raw_numbers):
            raw_num_str = str(int(raw_num)) if raw_num == int(raw_num) else str(raw_num)
            if raw_num_str == source_num and raw_num_str not in processed_numbers and (j + 1) not in processed_positions:
                raw_pos = j + 1
                if raw_pos == asc_forward_pos:
                    matches.append((source_num, raw_pos, asc_pattern[i % 9], f"Başlangıç (Artan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
                if raw_pos == asc_backward_pos:
                    matches.append((source_num, raw_pos, asc_pattern[(len(referelik) - 1 - i) % 9], f"Sondan (Artan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
                if raw_pos == desc_forward_pos:
                    matches.append((source_num, raw_pos, desc_pattern[i % 9], f"Başlangıç (Azalan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
                if raw_pos == desc_backward_pos:
                    matches.append((source_num, raw_pos, desc_pattern[8 - ((len(referelik) - 1 - i) % 9)], f"Sondan (Azalan sıralama)"))
                    processed_numbers.add(source_num)
                    processed_positions.add(raw_pos)
                    break
    return matches

def calculate_value_position_percentages_sorted(sorted_raw_numbers):
    position_rules = {
        '1': [5],
        '2': [2, 8],
        '3': [5],
        '7': [2, 3, 7, 8],
        '8': [2, 3, 7, 8],
        '9': [3, 4, 6, 7],
        '10': [1, 2, 8, 9],
        '16': [1, 2, 8, 9],
        '75': [2, 3, 4, 6, 7, 8],
        '84': [3, 4, 5, 6, 7],
        '93': [1, 2, 3, 7, 8, 9],
        '99': [3, 4, 5, 6, 7]
    }
    
    value_percentages = {}
    for i, num in enumerate(sorted_raw_numbers):
        num_str = str(int(num)) if num == int(num) else str(num)
        total_possible_positions = 0
        valid_positions_count = 0
        
        current_position = i + 1
        if num_str in position_rules:
            valid_positions = position_rules[num_str]
            total_possible_positions = len(valid_positions)
            if current_position in valid_positions:
                valid_positions_count += 1
        else:
            for digit in num_str:
                if digit in position_rules:
                    valid_positions = position_rules[digit]
                    total_possible_positions += len(valid_positions)
                    if current_position in valid_positions:
                        valid_positions_count += 1
        
        if total_possible_positions > 0:
            percentage = (valid_positions_count / total_possible_positions) * 100
        else:
            percentage = 0.0
        value_percentages[num_str] = percentage
    
    return value_percentages

def calculate_value_position_percentages(raw_numbers):
    position_rules = {
        '0': [1, 9],
        '1': [1, 5, 9],
        '2': [1, 9],
        '3': [4, 6],
        '7': [2, 3, 7, 8],
        '8': [2, 8],
        '9': [4, 6],
        '10': [1, 9],
        '16': [1, 9],
        '75': [2, 3, 7, 8],
        '84': [3, 4, 6, 7],
        '93': [2,3,7,8],
        '99': [4,5,6]
    }
    
    value_percentages = {}
    for i, num in enumerate(raw_numbers):
        num_str = str(int(num)) if num == int(num) else str(num)
        total_possible_positions = 0
        valid_positions_count = 0
        
        current_position = i + 1
        if num_str in position_rules:
            valid_positions = position_rules[num_str]
            total_possible_positions = len(valid_positions)
            if current_position in valid_positions:
                valid_positions_count += 1
        else:
            for digit in num_str:
                if digit in position_rules:
                    valid_positions = position_rules[digit]
                    total_possible_positions += len(valid_positions)
                    if current_position in valid_positions:
                        valid_positions_count += 1
        
        if total_possible_positions > 0:
            percentage = (valid_positions_count / total_possible_positions) * 100
        else:
            percentage = 0.0
        value_percentages[num_str] = percentage
    
    return value_percentages

def analyze_positions(numbers):
    left_count_numbers = ["0", "2", "8", "84", "1", "9"]
    right_count_numbers = ["16", "93", "99", "3", "75", "10"]
    total_count = len(numbers)
    positions = []
    
    for i, num in enumerate(numbers):
        num_str = str(int(num)) if num == int(num) else str(num)
        pos = i + 1
        if num_str in left_count_numbers:
            positions.append(pos)  # Soldan pozisyon
        elif num_str in right_count_numbers:
            positions.append(total_count - pos + 1)  # Sağdan pozisyon
        else:
            positions.append(pos)  # Tanımlı kural yoksa soldan pozisyon
    
    return positions

def analyze_neighbors(numbers, value_percentages, label):
    left_count_numbers = ["0", "2", "8", "84", "1", "9"]
    right_count_numbers = ["16", "93", "99", "3", "75", "10"]
    print(f"\n{label} Yüzdesi 0'dan Büyük Olan Değerlerin Sol ve Sağ Analizi:")
    found = False
    total_count = len(numbers)
    
    for num_str, percentage in value_percentages.items():
        if percentage > 0:
            found = True
            num = float(num_str)
            try:
                idx = numbers.index(num)
                print(f"\nYüzdesi 0'dan büyük olan değer: {num_str} (%{percentage:.2f})")
                
                # Hedef değerin pozisyonu
                target_pos = idx + 1
                if num_str in left_count_numbers:
                    pos_label = f"Soldan Pozisyon: {target_pos}"
                elif num_str in right_count_numbers:
                    pos_label = f"Sağdan Pozisyon: {total_count - target_pos + 1}"
                else:
                    pos_label = f"Pozisyon: {target_pos} (Tanımlı pozisyon kuralı yok)"
                print(f"Hedef değer: {num_str}, {pos_label}")
                
                # Sol komşu
                if idx > 0:
                    left_num = numbers[idx - 1]
                    left_num_str = str(int(left_num)) if left_num == int(left_num) else str(left_num)
                    left_pos = idx
                    if left_num_str in left_count_numbers:
                        print(f"Sol komşu: {left_num_str}, Soldan Pozisyon: {left_pos}")
                    elif left_num_str in right_count_numbers:
                        print(f"Sol komşu: {left_num_str}, Sağdan Pozisyon: {total_count - left_pos + 1}")
                    else:
                        print(f"Sol komşu: {left_num_str}, (Tanımlı pozisyon kuralı yok)")
                else:
                    if len(numbers) >= 9:
                        left_num = numbers[8]
                        left_num_str = str(int(left_num)) if left_num == int(left_num) else str(left_num)
                        left_pos = 9
                        if left_num_str in left_count_numbers:
                            print(f"Sol komşu: {left_num_str} (9. pozisyon), Soldan Pozisyon: {left_pos}")
                        elif left_num_str in right_count_numbers:
                            print(f"Sol komşu: {left_num_str} (9. pozisyon), Sağdan Pozisyon: {total_count - left_pos + 1}")
                        else:
                            print(f"Sol komşu: {left_num_str} (9. pozisyon), (Tanımlı pozisyon kuralı yok)")
                    else:
                        left_num = None
                        left_pos = None
                        print("Sol komşu: Yok (Dizi 9. pozisyona sahip değil)")
                
                # Sağ komşu
                if idx < len(numbers) - 1:
                    right_num = numbers[idx + 1]
                    right_num_str = str(int(right_num)) if right_num == int(right_num) else str(right_num)
                    right_pos = idx + 2
                    if right_num_str in left_count_numbers:
                        print(f"Sağ komşu: {right_num_str}, Soldan Pozisyon: {right_pos}")
                    elif right_num_str in right_count_numbers:
                        print(f"Sağ komşu: {right_num_str}, Sağdan Pozisyon: {total_count - right_pos + 1}")
                    else:
                        print(f"Sağ komşu: {right_num_str}, (Tanımlı pozisyon kuralı yok)")
                else:
                    if len(numbers) >= 1:
                        right_num = numbers[0]
                        right_num_str = str(int(right_num)) if right_num == int(right_num) else str(right_num)
                        right_pos = 1
                        if right_num_str in left_count_numbers:
                            print(f"Sağ komşu: {right_num_str} (1. pozisyon), Soldan Pozisyon: {right_pos}")
                        elif right_num_str in right_count_numbers:
                            print(f"Sağ komşu: {right_num_str} (1. pozisyon), Sağdan Pozisyon: {total_count - right_pos + 1}")
                        else:
                            print(f"Sağ komşu: {right_num_str} (1. pozisyon), (Tanımlı pozisyon kuralı yok)")
                    else:
                        right_num = None
                        right_pos = None
                        print("Sağ komşu: Yok (Dizi 1. pozisyona sahip değil)")
                
                neighbor_positions = [target_pos]
                if left_pos is not None:
                    neighbor_positions.append(left_pos)
                if right_pos is not None:
                    neighbor_positions.append(right_pos)
                if len(neighbor_positions) > 1:
                    sorted_positions = sorted(neighbor_positions)
                    median_index = len(sorted_positions) // 2
                    median_position = sorted_positions[median_index]
                    print(f"Komşular ve hedef değer pozisyonları ({neighbor_positions}): Ortanca Pozisyon = {median_position}")
                else:
                    print(f"Komşular ve hedef değer pozisyonları: Yeterli komşu yok, sadece pozisyon {target_pos} var")
            except ValueError:
                print(f"Değer {num_str} dizide bulunamadı.")
    if not found:
        print("Yüzdesi 0'dan büyük olan değer bulunamadı.")

def find_median_for_positions(numbers, positions):
    valid_positions = []
    for pos in positions:
        if pos - 1 < len(numbers):
            valid_positions.append(pos)
    if valid_positions:
        sorted_positions = sorted(valid_positions)
        n = len(sorted_positions)
        if n % 2 == 0:
            return (sorted_positions[n//2 - 1] + sorted_positions[n//2]) / 2
        else:
            return sorted_positions[n//2]
    return None

def get_middle_value(triplet):
    """Üçlü bir listedeki sayıları sıralayıp ortadaki sayıyı döndürür."""
    sorted_triplet = sorted(triplet)
    return sorted_triplet[1]

def create_9x3_matrix(values):
    """9 değerden 9x3 matris oluşturur, 4. ve 5. pozisyonları doğru hesaplar."""
    middle_values = []
    for i in range(9):
        triplet = [values[i], values[(i + 1) % 9], values[(i + 2) % 9]]
        middle_values.append(get_middle_value(triplet))
    
    # Schema'yı, 4. ve 5. pozisyonları doğru yansıtacak şekilde güncelle
    schema = [
        [7, 8, 0],  # 8-9-1
        [8, 0, 1],  # 9-1-2
        [0, 1, 2],  # 1-2-3
        [1, 2, 3],  # 2-3-4 (4. pozisyon için)
        [2, 3, 4],  # 3-4-5 (5. pozisyon için)
        [3, 4, 5],  # 4-5-6
        [4, 5, 6],  # 5-6-7
        [5, 6, 7],  # 6-7-8
        [6, 7, 8]   # 7-8-9
    ]
    
    matrix = []
    for row_indices in schema:
        row = [middle_values[i] for i in row_indices]
        matrix.append(row)
    
    return matrix

def print_matrix(matrix):
    """9x3 matrisi düzgün bir şekilde yazdırır ve her satırın toplamının 9'a bölümünden kalanını gösterir."""
    print("\nSonuç Matrisi (9x3) ve Satır Toplamlarının 9'a Bölümünden Kalanları:")
    for i, row in enumerate(matrix):
        row_sum = sum(row)  # Satırdaki değerlerin toplamını hesapla
        mod_9 = row_sum % 9  # Toplamın 9'a bölümünden kalanını hesapla
        print(f"Satır {i+1}: {' '.join(map(str, row))} | Toplam: {row_sum} | 9'a bölümünden kalan: {mod_9}")

def to_base_9(number):
    """Bir sayıyı 9 tabanına çevirir."""
    if number == 0:
        return "0"
    digits = []
    while number:
        digits.append(int(number % 9))
        number //= 9
    return "".join(str(d) for d in digits[::-1])

def create_9x9_matrix(positions):
    # Önce 9x3 matrisini oluştur
    matrix_9x3 = create_9x3_matrix(positions)
    
    # 9x3 matrisinin 2. sütununu al (indeks 1)
    second_column = [row[1] for row in matrix_9x3]
    
    # 9x9 matrisini oluştur
    matrix_9x9 = []
    for i in range(9):
        # İlk satır, 9x3 matrisinin 2. sütunu olacak
        if i == 0:
            row = second_column
        else:
            # Diğer satırlar, 2. sütunun elemanlarını i kadar sağa kaydırarak oluşturulacak
            row = second_column[i:] + second_column[:i]
        matrix_9x9.append(row)
    
    return matrix_9x9

# Matrisin izini hesapla
def calculate_trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def referans1_analizi(raw_numbers):
    """
    Referans1 analizi (güncellenmiş):
    - 5. pozisyondaki değeri (4. indeks) referans alır,
    - array1 / array2'den sola dayalı seçilen elemanlarla 1a/2a oluşturur,
    - 3a'yi (raw_numbers birleştirmesi) hazırlar,
    - Sonra:
        - 1a ile 3a1: iki aşamalı kontrol (digit + array),
        - 2a ile 3a2: aynı kontrol.
    - Digit check kuralı (DÜZELTME):
        * Her basamak için array'lerdeki 2 basamaklı değerler de kontrol edilmeli
        * Kırpılan elementlerin orijinal tüm basamakları incelenmeli
        * Tek↔Tek: her iki basamak tam eşleşmeli,
        * Tek↔Çift: tek haneli tarafın basamağı en az bir basamakla eşleşmeli,
        * Çift↔Çift: her iki tarafın da en az bir basamağı karşı tarafta eşleşmeli.
    """
    print("\n" + "="*80)
    print("REFERANS1 ANALİZİ - DETAYLI İKİ AŞAMALI KONTROL (DÜZELTME)")
    print("="*80)

    if len(raw_numbers) < 5:
        print("Raw results'ta en az 5 değer bulunmalı!")
        return

    # referans1
    referans1_float = raw_numbers[4]
    referans1 = str(int(referans1_float)) if referans1_float == int(referans1_float) else str(referans1_float)
    print(f"Referans1 değeri: {referans1} (5. pozisyon, 4. indeks)")

    # global array'ler
    array1 = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
    array2 = ["10", "75", "3", "99", "93", "16", "7", "9", "1", "84", "8", "2", "0"]

    # referans pozisyonları
    pos1 = array1.index(referans1) if referans1 in array1 else -1
    pos2 = array2.index(referans1) if referans1 in array2 else -1
    if pos1 == -1 or pos2 == -1:
        print(f"Hata: Referans1 değeri ({referans1}) bir veya her iki arrayda bulunamadı!")
        return

    # selected1 / selected2 (soldan en fazla 4)
    left_count1 = min(4, pos1)
    start1 = pos1 - left_count1
    end1 = len(array1)
    selected1 = array1[start1:end1]

    left_count2 = min(4, pos2)
    start2 = pos2 - left_count2
    end2 = len(array2)
    selected2 = array2[start2:end2]

    sayı_1a = "".join(selected1)
    sayı_2a = "".join(selected2)

    print(f"Array1'den seçilenler: {selected1} (poz {start1}-{end1-1}) -> 1a: {sayı_1a}")
    print(f"Array2'den seçilenler: {selected2} (poz {start2}-{end2-1}) -> 2a: {sayı_2a}")

    # 3a (raw_numbers birleştirmesi)
    raw_strings = [str(int(v)) if v == int(v) else str(v) for v in raw_numbers]
    sayı_3a_base = "".join(raw_strings)

    # referansın 3a içindeki başlangıç ve bitiş pozisyonu
    start_ref_in_3a = sum(len(s) for s in raw_strings[:4])
    len_ref = len(raw_strings[4])
    end_ref_in_3a = start_ref_in_3a + len_ref

    # sağda ne kadar var
    current_right_len = len(sayı_3a_base) - end_ref_in_3a
    right_selected1 = selected1[pos1 - start1 + 1:]
    required_right_len1 = sum(len(e) for e in right_selected1)
    right_selected2 = selected2[pos2 - start2 + 1:]
    required_right_len2 = sum(len(e) for e in right_selected2)
    required_right_len = max(required_right_len1, required_right_len2)

    # eksikse array'lerden ekleme (önce array1 sonra array2)
    sayı_3a = sayı_3a_base
    if current_right_len < required_right_len:
        missing = required_right_len - current_right_len
        add = ""
        idx = end1
        while len(add) < missing and idx < len(array1):
            add += array1[idx]
            idx += 1
        if len(add) < missing:
            idx2 = end2
            while len(add) < missing and idx2 < len(array2):
                add += array2[idx2]
                idx2 += 1
        sayı_3a = sayı_3a_base + add

    print(f"3a (hazırlanan): {sayı_3a}")

    # 3a1 ve 3a2 başlangıç indeksleri
    start_3a1_pos = sum(len(s) for s in raw_strings[:max(0, 4 - left_count1)]) if left_count1 > 0 else sum(len(s) for s in raw_strings[:4])
    start_3a2_pos = sum(len(s) for s in raw_strings[:max(0, 4 - left_count2)]) if left_count2 > 0 else sum(len(s) for s in raw_strings[:4])

    sayı_3a1 = sayı_3a[start_3a1_pos : start_3a1_pos + len(sayı_1a)]
    sayı_3a2 = sayı_3a[start_3a2_pos : start_3a2_pos + len(sayı_2a)]

   # --- Uyumlanmış uzunluklar (kırpma) ---
    min_len_1 = min(len(sayı_1a), len(sayı_3a1))
    sayı_1a = sayı_1a[:min_len_1]
    sayı_3a1 = sayı_3a1[:min_len_1]
    
    min_len_2 = min(len(sayı_2a), len(sayı_3a2))
    sayı_2a = sayı_2a[:min_len_2]
    sayı_3a2 = sayı_3a2[:min_len_2]
    
    print(f"3a1 (kırpılmış): {sayı_3a1}")
    print(f"3a2 (kırpılmış): {sayı_3a2}")

    # --- Kontrol sözlükleri ---
    digit_check = {
        "0": ["0"],
        "1": ["1", "6"],
        "2": ["2"],
        "3": ["3"],
        "4": ["8", "4"],
        "5": ["7", "5"],
        "6": ["6"],
        "7": ["7", "5"],
        "8": ["8"],
        "9": ["9"]
    }


    def digit_check_ok(element: str, slice_target: str, reference_array):
        """
        - Tek↔Tek: Sadece TAM eşleşme, eşleşme yoksa kesinlikle False
        - Tek↔Çift: tek tarafın basamağı en az bir basamakla eşleşmeli
        - Çift↔Çift: her iki tarafın da en az bir basamağı karşı tarafta eşleşmeli
        """
        def basamak_ve_array_uyum(ch1, ch2):
            allowed = digit_check.get(ch1, [ch1])
            if ch2 in allowed:
                return True
            for arr_val in reference_array:
                if len(arr_val) == 2 and ch1 in arr_val and ch2 in arr_val:
                    return True
            return False
    
        # 🔴 Tek ↔ Tek
        if len(element) == 1 and len(slice_target) == 1:
            # Eşleşme yoksa başka kontrole bakmadan kesin False
            if element == slice_target:
                return True, 1.0
            else:
                return False, 0.0
    
        # Tek ↔ Çift
        elif len(element) == 1 or len(slice_target) == 1:
            tek  = element if len(element) == 1 else slice_target
            çift = slice_target if len(element) == 1 else element
            any_match = any(basamak_ve_array_uyum(tek, ch) for ch in çift)
            return any_match, 1.0 if any_match else 0.0
    
        # Çift ↔ Çift
        else:
            match_elem   = any(basamak_ve_array_uyum(ch, slice_target[i] if i < len(slice_target) else ch)
                               for i, ch in enumerate(element))
            match_target = any(basamak_ve_array_uyum(slice_target[i], ch)
                               for i, ch in enumerate(slice_target))
            matches = sum(basamak_ve_array_uyum(ch, slice_target[i] if i < len(slice_target) else ch)
                          for i, ch in enumerate(element))
            ratio = matches / max(len(element), len(slice_target))
            return match_elem and match_target, ratio

    # --- İKİ AŞAMALI KONTROL ---
    def two_stage_check(selected_array, sayı_a, sayı_3ax, ref_array, which):
        results = []
        current_pos = 0

        print(f"\n{which} için detaylı basamak kontrolü:")
        
        for idx, element in enumerate(selected_array):
            elem_len = len(element)
            
            # Kırpma durumu kontrolü
            available_length = len(sayı_3ax) - current_pos
            if available_length <= 0:
                break
                
            # Eğer element kırpılacaksa, slice'ı mevcut uzunluk kadar al
            actual_slice_len = min(elem_len, available_length)
            slice_target = sayı_3ax[current_pos: current_pos + actual_slice_len]
            
            # Kırpılma durumu belirleme
            element_kirpildi = actual_slice_len < elem_len
            
            # ÖNEMLİ: Array değeri kırpıldıysa, orijinal element ile karşılaştır
            if element_kirpildi:
                print(f"    UYARI: Element '{element}' kırpıldı! Slice: '{slice_target}' (orijinal element uzunluğu: {elem_len}, slice uzunluğu: {actual_slice_len})")
                
            first_ok, match_ratio = digit_check_ok(element, slice_target, ref_array)

            print(f"  Element '{element}' vs Slice '{slice_target}':")
            
            # Kırpılmış durum için özel kontrol
            if element_kirpildi:
                print(f"    KІРPILMIŞ ELEMENT ANALİZİ - Orijinal '{element}' tüm basamakları slice '{slice_target}' ile karşılaştırılıyor")
            
            # Her basamak için detaylı kontrol
            basamak_detayları = []
            
            # ÖNEMLI DEĞİŞİKLİK: Kırpılmış durumda orijinal elementin tüm basamakları kontrol edilir
            for i, ch in enumerate(element):
                if i < len(slice_target):
                    slice_ch = slice_target[i]
                    # Normal digit check
                    allowed = digit_check.get(ch, [ch])
                    normal_match = slice_ch in allowed
                    
                    # Array'deki 2 basamaklı değerler kontrolü
                    array_matches = []
                    for arr_val in ref_array:
                        if len(arr_val) == 2 and ch in arr_val and slice_ch in arr_val:
                            array_matches.append(arr_val)
                    
                    basamak_detayları.append({
                        "element_basamak": ch,
                        "slice_basamak": slice_ch,
                        "normal_match": normal_match,
                        "array_matches": array_matches,
                        "final_match": normal_match or len(array_matches) > 0,
                        "basamak_kirpildi": False
                    })
                    
                    print(f"    Basamak {i}: '{ch}' vs '{slice_ch}' -> Normal: {normal_match}, Array eşleşmeleri: {array_matches}, Final: {normal_match or len(array_matches) > 0}")
                
                else:
                    # Slice'ta karşılığı olmayan basamaklar (kırpılan kısım)
                    print(f"    Basamak {i}: '{ch}' -> KІРPILDI (slice'ta karşılığı yok)")
                    basamak_detayları.append({
                        "element_basamak": ch,
                        "slice_basamak": None,
                        "normal_match": False,
                        "array_matches": [],
                        "final_match": False,
                        "basamak_kirpildi": True
                    })

            # DÜZELTME: Array check - slice'ın hangi array elementlerinden oluştuğunu kontrol et
            matched_in_array = []
            found_array_elements = []
            
            if first_ok:
                # Element'in hangi array parçalarından oluştuğunu bul
                element_remaining = element
                element_parts = []
                current_element_pos = 0
                
                for array_elem in selected_array:
                    if current_element_pos >= len(element):
                        break
                    if element_remaining.startswith(array_elem):
                        element_parts.append(array_elem)
                        element_remaining = element_remaining[len(array_elem):]
                        current_element_pos += len(array_elem)
                
                # Slice'ın hangi array parçalarından oluştuğunu bul 
                slice_remaining = slice_target
                slice_parts = []
                current_slice_pos = 0
                
                # Slice için selected_array'den parçaları bul
                temp_pos = 0
                for i, array_elem in enumerate(selected_array):
                    if temp_pos > current_pos:  # Bu element slice'dan sonra başlıyor
                        break
                    elem_start_in_combined = sum(len(selected_array[j]) for j in range(i))
                    elem_end_in_combined = elem_start_in_combined + len(array_elem)
                    
                    # Bu array elementi slice ile kesişiyor mu?
                    slice_start_in_combined = current_pos
                    slice_end_in_combined = current_pos + len(slice_target)
                    
                    if elem_start_in_combined < slice_end_in_combined and elem_end_in_combined > slice_start_in_combined:
                        # Kesişme var
                        overlap_start = max(elem_start_in_combined, slice_start_in_combined)
                        overlap_end = min(elem_end_in_combined, slice_end_in_combined)
                        
                        if overlap_end > overlap_start:
                            # Gerçekten kesişiyor
                            elem_part_start = overlap_start - elem_start_in_combined
                            elem_part_end = overlap_end - elem_start_in_combined
                            elem_part = array_elem[elem_part_start:elem_part_end]
                            
                            if elem_part:
                                slice_parts.append((array_elem, elem_part))
                
                print(f"    Element '{element}' array parçaları: {element_parts}")
                print(f"    Slice '{slice_target}' array parçaları: {[f'{elem}({part})' for elem, part in slice_parts]}")
                
                # Array check: Element array parçalarından EN AZ BİRİ slice array parçalarında var mı?
                array_check_passed = False
                array_check_details = []
                matching_parts = []
                
                for elem_part in element_parts:
                    # Bu element parçası slice'daki array parçalarında var mı?
                    found_in_slice = False
                    matching_slice_parts = []
                    
                    for slice_array_elem, slice_part in slice_parts:
                        if elem_part == slice_array_elem or elem_part in slice_array_elem:
                            found_in_slice = True
                            matching_slice_parts.append(slice_array_elem)
                    
                    array_check_details.append({
                        "element_part": elem_part,
                        "found_in_slice_arrays": found_in_slice,
                        "matching_slice_parts": matching_slice_parts
                    })
                    
                    if found_in_slice:
                        array_check_passed = True  # En az bir eşleşme bulundu
                        matching_parts.append(elem_part)
                
                print(f"    Array check detayı: {array_check_details}")
                print(f"    Array check sonucu: {'GEÇTİ' if array_check_passed else 'GEÇEMEDİ'} (en az bir parça eşleşmesi: {matching_parts})")
                
                # Sonuçları ayarla
                if array_check_passed:
                    matched_in_array = matching_parts  # Sadece eşleşen parçalar
                    found_array_elements = [elem for elem, part in slice_parts]
                else:
                    matched_in_array = []
                    found_array_elements = []
                    # Array check geçemediyse, digit check'i de geçemez
                    first_ok = False

            # Result dictionary oluştur
            result_dict = {
                "element": element,  # Orijinal element (kırpılmamış)
                "pos_in_a": current_pos,
                "slice_target": slice_target,  # Gerçek slice (kırpılmış olabilir)
                "passed_digit_check": first_ok,
                "match_ratio": match_ratio,
                "array_match": matched_in_array,        
                "found_array_elements": found_array_elements,
                "basamak_detayları": basamak_detayları,
                "element_kirpildi": element_kirpildi,  # Kırpılma durumu
                "orijinal_uzunluk": elem_len,
                "slice_uzunluk": actual_slice_len
            }
            
            results.append(result_dict)
            current_pos += actual_slice_len  # Gerçek slice uzunluğu kadar ilerle

        # yazdırma
        print(f"\n{which} için iki aşamalı sonuçlar (soldan sağa):")
        for r in results:
            kirpma_info = f" [KІРPILDI: {r['orijinal_uzunluk']}→{r['slice_uzunluk']}]" if r["element_kirpildi"] else ""
            if r["passed_digit_check"]:
                print(f"  ✓ Element '{r['element']}' -> slice '{r['slice_target']}'{kirpma_info} | "
                      f"array-match: {r['array_match']} | "
                      f"array-elements intersect: {r['found_array_elements']}")
            else:
                print(f"  x Element '{r['element']}' -> slice '{r['slice_target']}'{kirpma_info} | digit-check: HAYIR")

        return results

    # çalıştır
    sonuç1 = two_stage_check(selected1, sayı_1a, sayı_3a1, array1, "A1 (1a vs 3a1)")
    sonuç2 = two_stage_check(selected2, sayı_2a, sayı_3a2, array2, "A2 (2a vs 3a2)")

    # --- Özet raw numbers ve slice kesişimleri ---
    raw_matches_1 = []
    raw_matches_2 = []
    
    def find_matching_raw_numbers(slice_str, raw_numbers):
        matches = []
        for val in raw_numbers:
            val_str = str(int(val)) if val == int(val) else str(val)
            if val_str in slice_str:
                matches.append(val)
        return matches
    
    for r in sonuç1:
        if r["passed_digit_check"] and r["array_match"]:
            slice_matches = find_matching_raw_numbers(r["slice_target"], raw_numbers)
            element_matches = find_matching_raw_numbers(r["element"], raw_numbers)
            r["raw_slice_matches"] = slice_matches
            r["raw_element_matches"] = element_matches
            raw_matches_1.extend(slice_matches + element_matches)
    
    for r in sonuç2:
        if r["passed_digit_check"] and r["array_match"]:
            slice_matches = find_matching_raw_numbers(r["slice_target"], raw_numbers)
            element_matches = find_matching_raw_numbers(r["element"], raw_numbers)
            r["raw_slice_matches"] = slice_matches
            r["raw_element_matches"] = element_matches
            raw_matches_2.extend(slice_matches + element_matches)
    
    # tekrar set ile temizle
    raw_matches_1 = list(set(raw_matches_1))
    raw_matches_2 = list(set(raw_matches_2))
    ortak = list(set(raw_matches_1).intersection(set(raw_matches_2)))
    tüm = list(set(raw_matches_1 + raw_matches_2))
    
    # yazdır
    print("\n" + "-"*60)
    print("ÖZET - RAW NUMBERS ve Slice Kesişimleri")
    print("-"*60)
    print("A1 tarafından eşleşen raw numbers:", raw_matches_1 if raw_matches_1 else "Yok")
    print("A2 tarafından eşleşen raw numbers:", raw_matches_2 if raw_matches_2 else "Yok")
    print("Her iki tarafta ortak raw numbers:", ortak if ortak else "Yok")
    print("Toplam bulunan raw numbers:", tüm if tüm else "Yok")
    
    # detaylı yazdırma
    print("\nDetaylı slice kesişimleri A1:")
    for r in sonuç1:
        if "raw_slice_matches" in r:
            print(f"  Element '{r['element']}' slice '{r['slice_target']}' -> raw slice matches: {r['raw_slice_matches']}, element matches: {r['raw_element_matches']}")
    
    print("\nDetaylı slice kesişimleri A2:")
    for r in sonuç2:
        if "raw_slice_matches" in r:
            print(f"  Element '{r['element']}' slice '{r['slice_target']}' -> raw slice matches: {r['raw_slice_matches']}, element matches: {r['raw_element_matches']}")

    return {
        "sonuç1": sonuç1,
        "sonuç2": sonuç2,
        "raw_matches_1": raw_matches_1,
        "raw_matches_2": raw_matches_2,
        "ortak": ortak,
        "tüm": tüm
    }


       
while True:
    sayac = sayac + 1
    temp_user_input = random.randint(1, 9)
    first_n_elements, _, raw_results, _, raw_yuzdeler = print_first_n_digits(temp_user_input, n)
    try:
        first_element = first_n_elements[0]
        first_element_int = int(first_element)
        user_input = first_element_int % 10
    except (ValueError, IndexError):
        continue
    if user_input == 0:
        continue
    first_n_elements, transformations, raw_results, results, raw_yuzdeler = print_first_n_digits(user_input, n)
    try:
        final_first_element = first_n_elements[0]
        final_first_element_int = int(final_first_element)
        final_first_digit = final_first_element_int % 10
        if final_first_digit != user_input:
            continue
    except (ValueError, IndexError):
        continue
    if len(raw_results) != 5 or any(len(tup) != 2 for tup in raw_results) or raw_results[-1][1] is not None:
        continue
    flat_raw_values = [item for tup in raw_results for item in tup if item is not None]
    non_zero_raw_values = [x for x in flat_raw_values if x != "0"]
    unique_non_zero_raw_values = set(non_zero_raw_values)
    unique_elements = set(first_n_elements)
    if len(unique_non_zero_raw_values) == len(non_zero_raw_values) and len(unique_elements) == len(first_n_elements):
        raw_numbers = []
        for val in flat_raw_values:
            try:
                raw_numbers.append(float(val))
            except ValueError:
                raw_numbers.append(float(val[0]))
        sorted_raw_numbers = sorted(raw_numbers)
        print("Raw Results Analizi:")
        print(f"Raw Results (sıralanmamış): {raw_numbers}")
        print(f"Raw Results (küçükten büyüğe sıralı): {sorted_raw_numbers}")
        
        # Pozisyonları hesapla
        positions = analyze_positions(raw_numbers)
        print("\nSıralanmamış Raw Results Pozisyon Analizi:")
        for i, (num, pos) in enumerate(zip(raw_numbers, positions)):
            num_str = str(int(num)) if num == int(num) else str(num)
            print(f"Değer: {num_str}, Pozisyon: {pos}")
        
        # Pozisyonları kullanarak 9x3 matris oluştur
        matrix = create_9x3_matrix(positions)
        print_matrix(matrix)
        
        # Pozisyonları kullanarak 9x9 matris oluştur
        matrix_9x9 = create_9x9_matrix(positions)
        print("\n9x9 Matris (Pozisyonlara Göre):")
        for row in matrix_9x9:
            print(" ".join(map(str, row)))
        
        # Matrisin izini hesapla ve yazdır
        trace = calculate_trace(matrix_9x9)
        print(f"\nMatrisin İzi: {trace}")
        
        # REFERANS1 ANALİZİNİ ÇALIŞTIR
        referans1_analizi(raw_numbers)
        
        value_percentages = calculate_value_position_percentages_sorted(sorted_raw_numbers)
        
        if len(sorted_raw_numbers) >= 5:
            fifth_value = sorted_raw_numbers[4]
            print(f"\n5. değer: {fifth_value}")
            arr = ["0", "2", "8", "84", "1", "9", "7", "16", "93", "99", "3", "75", "10"]
            symmetric_positions = []
            non_symmetric_positions = []
            try:
                fifth_index = arr.index(str(fifth_value))
            except ValueError:
                fifth_index = None
            symmetric_values = []
            if fifth_index is not None:
                for i in range(1, 8):
                    left_index = fifth_index - i
                    right_index = fifth_index + i
                    if left_index >= 0:
                        left_value = arr[left_index]
                        if left_value != str(fifth_value):
                            symmetric_values.append((left_value, -i))
                    if right_index < len(arr):
                        right_value = arr[right_index]
                        if right_value != str(fifth_value):
                            symmetric_values.append((right_value, i))
            for val, offset in symmetric_values:
                if float(val) in raw_numbers:
                    val_pos = [i + 1 for i, x in enumerate(raw_numbers) if x == float(val)]
                    symmetric_positions.append((val, val_pos, offset))
            for val in arr:
                if float(val) in raw_numbers and val != str(fifth_value) and val not in [v[0] for v in symmetric_values]:
                    val_pos = [i + 1 for i, x in enumerate(raw_numbers) if x == float(val)]
                    non_symmetric_positions.append((val, val_pos))
            
            position_groups = [
                ([9, 1, 2], "9.-1.-2. pozisyonlar"),
                ([1, 2, 3], "1.-2.-3. pozisyonlar"),
                ([2, 3, 4], "2.-3.-4. pozisyonlar"),
                ([3, 4, 5], "3.-4.-5. pozisyonlar"),
                ([4, 5, 6], "4.-5.-6. pozisyonlar"),
                ([5, 6, 7], "5.-6.-7. pozisyonlar"),
                ([6, 7, 8], "6.-7.-8. pozisyonlar"),
                ([7, 8, 9], "7.-8.-9. pozisyonlar"),
                ([8, 9, 1], "8.-9.-1. pozisyonlar")
            ]
            for positions_group, label in position_groups:
                median = find_median_for_positions(raw_numbers, positions_group)
            
        rastgele_sayi2 = random.randint(1, 5)
        valid_values = [7, 8, 9, "10", "16"]
        while True:
            if fifth_value in sorted_raw_numbers:
                fifth_value_index_sorted = sorted_raw_numbers.index(fifth_value)
                target_value = float(valid_values[rastgele_sayi2 - 1])
                side = None
                left_pos_sorted = fifth_value_index_sorted - 1
                right_pos_sorted = fifth_value_index_sorted + 1
                if left_pos_sorted >= 0 and sorted_raw_numbers[left_pos_sorted] == target_value:
                    side = "Sol"
                elif right_pos_sorted < len(sorted_raw_numbers) and sorted_raw_numbers[right_pos_sorted] == target_value:
                    side = "Sağ"
                if side is not None:
                    target_positions = [3, 6] if side == "Sol" else [4, 7]
                    target_values = []
                    for pos in target_positions:
                        pos_index = pos - 1
                        if pos_index < len(sorted_raw_numbers):
                            target_values.append(sorted_raw_numbers[pos_index])
                    for val in target_values:
                        sorted_positions = [i + 1 for i, x in enumerate(sorted_raw_numbers) if x == val]
                        raw_positions = [i + 1 for i, x in enumerate(raw_numbers) if x == float(val)]
                        val_str = str(int(val)) if val == int(val) else str(val)
                        if val_str in arr:
                            val_index = arr.index(val_str)
                            seven_index = arr.index("7")
                            if val_index > seven_index:
                                position_relative_to_seven = f"Sağda, {val_index - seven_index} pozisyon ötede"
                            elif val_index < seven_index:
                                position_relative_to_seven = f"Solda, {seven_index - val_index} pozisyon ötede"
                            else:
                                position_relative_to_seven = "7 ile aynı pozisyonda"
                        else:
                            position_relative_to_seven = "Değer arr dizisinde bulunamadı (Hata!)"
                    break
                else:
                    rastgele_sayi2 = random.randint(1, 5)
                    continue
            else:
                break
        
        myarray = [1,2,2,2,3,3,3,4,4,4,4,5,5,5,5,5,6,6,6,6,6,6,7,7,7,7,7,8,8,9]
        # Rastgele sayıyı yazdır
        rastgele_sayi2 = random.randint(1,9)
        print("Rastgele sayı: ", rastgele_sayi2)
        
        break