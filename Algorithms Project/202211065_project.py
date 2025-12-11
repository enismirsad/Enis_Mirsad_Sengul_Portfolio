import math
import matplotlib.pyplot as plt
import matplotlib.animation as animation

# İki nokta arasındaki Öklid mesafesini hesaplayan fonksiyon
def calculate_distance(x1, y1, x2, y2):
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

# Naive (brute-force) yöntemi ile en yakın nokta çiftini bulan fonksiyon
def naive_closest_pair(points):
    """
    Tüm nokta çiftlerini tek tek kontrol ederek
    en küçük mesafeyi ve bu mesafeyi oluşturan noktaları bulur.
    """
    min_dist = float('inf')  # Başlangıçta minimum mesafe sonsuz olarak tanımlanır
    closest_pair = None  # En yakın çift başlangıçta bilinmiyor
    # Tüm nokta çiftlerini dolaş
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            # İki nokta arasındaki mesafeyi hesapla
            dist = calculate_distance(points[i][0], points[i][1], points[j][0], points[j][1])
            # Daha küçük bir mesafe bulunursa güncelle
            if dist < min_dist:
                min_dist = dist
                closest_pair = (points[i], points[j])
    return closest_pair, min_dist  # En yakın çifti ve mesafeyi döndür

# Divide and Conquer algoritması (animasyonlu)
def closest_pair_rec(points_x, points_y, ax, depth=0, max_depth=7):
    """
    Divide and Conquer yöntemi ile en yakın nokta çiftini bulur.
    Noktalar x ve y eksenine göre sıralı olarak verilmelidir.
    Ayrıca animasyon için matplotlib ekseni ve derinlik sınırı da sağlanır.
    """
    # Az sayıda nokta kaldıysa veya maksimum derinliğe ulaşıldıysa brute-force yöntemi kullanılır
    if len(points_x) <= 3 or depth == max_depth:
        min_dist = float('inf')
        closest_pair = None
        for i in range(len(points_x)):
            for j in range(i + 1, len(points_x)):
                dist = calculate_distance(points_x[i][0], points_x[i][1], points_x[j][0], points_x[j][1])
                if dist < min_dist:
                    min_dist = dist
                    closest_pair = (points_x[i], points_x[j])
        return closest_pair, min_dist

    # Noktaları iki gruba bölmek için orta noktayı belirle
    mid = len(points_x) // 2
    left_x = points_x[:mid]  # Sol grup (x sırasına göre)
    right_x = points_x[mid:]  # Sağ grup (x sırasına göre)
    mid_x = points_x[mid][0]  # Orta noktayı belirleyen x koordinatı

    # Y sırasına göre sol ve sağ grupları ayır
    left_y = [p for p in points_y if p[0] <= mid_x]
    right_y = [p for p in points_y if p[0] > mid_x]

    # Bölme çizgisini animasyona ekle
    ax.plot([mid_x, mid_x], [ax.get_ylim()[0], ax.get_ylim()[1]], color='gray', linestyle='--', linewidth=1)
    plt.pause(0.5)  # Çizgiyi göstermek için bekleme

    # Sol ve sağ grupları ayrı ayrı işlemeye devam et
    left_pair, left_dist = closest_pair_rec(left_x, left_y, ax, depth + 1, max_depth)
    right_pair, right_dist = closest_pair_rec(right_x, right_y, ax, depth + 1, max_depth)

    # Sol ve sağ tarafın en küçük mesafesini karşılaştır
    if left_dist < right_dist:
        min_dist = left_dist
        closest_pair = left_pair
    else:
        min_dist = right_dist
        closest_pair = right_pair

    # Orta bölge (şerit) için mesafeleri kontrol et
    strip = [p for p in points_y if abs(p[0] - mid_x) < min_dist]

    # Şeritteki noktalar için en yakın çifti kontrol et
    for i in range(len(strip)):
        for j in range(i + 1, len(strip)):
            if strip[j][1] - strip[i][1] >= min_dist:  # Daha uzakta olanları kontrol etmeye gerek yok
                break
            dist = calculate_distance(strip[i][0], strip[i][1], strip[j][0], strip[j][1])
            if dist < min_dist:
                min_dist = dist
                closest_pair = (strip[i], strip[j])

    # Yakın noktaları animasyonda göster
    ax.plot(
        [closest_pair[0][0], closest_pair[1][0]],
        [closest_pair[0][1], closest_pair[1][1]],
        color='red',
        linewidth=2
    )
    plt.pause(0.5)

    return closest_pair, min_dist

# Ana fonksiyon: Dosyadan noktaları okuyup algoritmaları çalıştırır
def read_and_print_points(file_name):
    points = []  # Noktaları tutacak liste

    try:
        with open(file_name, 'r') as file:
            for line in file:
                line = line.strip()  # Satır sonu karakterlerini temizle
                if line:
                    x, y = map(float, line.split())  # Satırdaki koordinatları al
                    points.append((x, y))  # Listeye ekle

        # Naive yöntemle en yakın nokta çiftini bul
        naive_result, naive_dist = naive_closest_pair(points)
        print(f"Naive Yöntem:")
        print(f"En yakın nokta çifti: {naive_result[0]} ve {naive_result[1]}")
        print(f"Mesafe: {naive_dist:.2f} birim\n")

        # Divide and Conquer için noktaları sıralama
        points_x = sorted(points, key=lambda p: p[0])  # X eksenine göre sıralı
        points_y = sorted(points, key=lambda p: p[1])  # Y eksenine göre sıralı

        # Animasyon için matplotlib ekseni ayarla
        fig, ax = plt.subplots()
        ax.set_xlim(min(p[0] for p in points) - 1, max(p[0] for p in points) + 1)
        ax.set_ylim(min(p[1] for p in points) - 1, max(p[1] for p in points) + 1)
        ax.scatter([p[0] for p in points], [p[1] for p in points], color='blue')  # Noktaları çiz

        # Divide and Conquer algoritmasını çalıştır
        closest_pair, min_dist = closest_pair_rec(points_x, points_y, ax)

        # Sonuçları animasyona ekle
        ax.plot(
            [closest_pair[0][0], closest_pair[1][0]],
            [closest_pair[0][1], closest_pair[1][1]],
            color='yellow',
            linewidth=2
        )
        plt.pause(0.5)

        # Sonuçları yazdır
        print(f"Divide and Conquer Yöntemi:")
        print(f"En yakın nokta çifti: {closest_pair[0]} ve {closest_pair[1]}")
        print(f"Mesafe: {min_dist:.2f} birim")
        plt.show()

    except FileNotFoundError:
        print(f"'{file_name}' isimli dosya bulunamadı!")
    except Exception as e:
        print(f"Bir hata oluştu: {e}")

# Dosya adı ve ana fonksiyon çağrısı
file_name = "points_.txt"
read_and_print_points(file_name)
