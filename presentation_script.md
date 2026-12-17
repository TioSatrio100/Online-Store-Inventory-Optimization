# Текст выступления, 3 минуты / Naskah presentasi, 3 menit

Под каждым русским абзацем дан перевод на индонезийский.
Di bawah setiap paragraf Rusia ada terjemahan Indonesia.

Нумерация совпадает с `presentation/index.html` (8 слайдов). Полная версия на 15 слайдов — `presentation/full.html` и `docs/presentation_script_full.md`.
Nomor sama dengan `presentation/index.html` (8 slide). Versi lengkap 15 slide ada di `presentation/full.html` dan `docs/presentation_script_full.md`.

---

## Слайд 1. Титульный / Slide 1. Sampul (≈ 5 с)

Здравствуйте. Меня зовут Субагио Сатрио. Я расскажу, как выбрать размер заказа и страховой запас для интернет-магазина.

Halo. Nama saya Subagio Satrio. Saya akan menjelaskan cara memilih ukuran pesanan dan stok pengaman untuk toko online.

На слайде фото склада со штабелями паллет (Wikimedia Commons, CC BY 2.0, автор Shixart1985). Это иллюстрация, а не данные магазина. Можно показать на неё одной фразой: «Вот такой запас нужно держать в нужном количестве, не больше и не меньше».

Di slide ada foto gudang dengan tumpukan palet (Wikimedia Commons, CC BY 2.0, oleh Shixart1985). Ini ilustrasi, bukan data toko. Bisa ditunjuk dengan satu kalimat: «Stok seperti ini harus dijaga pada jumlah yang tepat, tidak lebih dan tidak kurang».

---

## Слайд 2. Задача / Slide 2. Masalah (≈ 20 с)

Магазин продаёт один товар, склад вмещает 400 штук, спрос случайный, в среднем 20 штук в день. Когда запас падает до точки s, мы заказываем партию Q, и она приходит через 5 дней.

Toko menjual satu barang, gudang menampung 400 unit, permintaan acak rata-rata 20 unit per hari. Ketika stok turun ke titik s, kita memesan partai Q, dan tiba 5 hari kemudian.

Нужно минимизировать годовые затраты на заказы, хранение и дефицит, а вероятность не остаться без товара держать не ниже 95 процентов. Стоимости и срок поставки — допущения задачи, а не данные реального магазина.

Kita perlu meminimalkan biaya tahunan untuk pemesanan, penyimpanan, dan kekurangan, dengan peluang tidak kehabisan barang minimal 95 persen. Biaya dan waktu pengiriman adalah asumsi soal, bukan data toko nyata.

---

## Слайд 3. Модель / Slide 3. Model (≈ 20 с)

Затраты — сумма трёх слагаемых. Заказы убывают с ростом партии, хранение растёт, дефицит убывает с ростом точки s. Это нелинейная непрерывная задача.

Biaya adalah jumlah tiga suku. Biaya pemesanan turun saat partai membesar, penyimpanan naik, kekurangan turun saat titik s naik. Ini masalah nonlinier dan kontinu.

Ограничения: пик запаса не выше склада, точка s не ниже 118,39 по требованию сервиса, партия не больше 400.

Batasannya: puncak stok tidak melebihi gudang, titik s minimal 118,39 sesuai syarat layanan, partai maksimal 400.

---

## Слайд 4. Методы / Slide 4. Metode (≈ 40 с)

Без склада оптимальная партия около 472 штук, но она не помещается. Поэтому ограничение склада активно: Q равно 500 минус s. Так задача сводится к одной переменной s.

Tanpa gudang, partai optimal sekitar 472 unit, tetapi tidak muat. Karena itu batasan gudang aktif: Q = 500 − s. Dengan begitu masalah menjadi satu variabel s.

На графике справа синяя кривая Q*(s) идёт выше оранжевой линии склада 500 минус s на всём отрезке, поэтому пунктир Q(s) повторяет линию склада. В таблице слева то же числами: при s равном 120,53 формула даёт 472,5, склад разрешает 379,5, берётся меньшее, затраты 50 443.

Pada grafik di kanan, kurva Q*(s) berada di atas garis gudang 500 − s di seluruh rentang, sehingga garis putus Q(s) mengikuti garis gudang. Tabel di kiri menunjukkan hal yang sama dengan angka: pada s = 120,53 rumus memberi 472,5, gudang mengizinkan 379,5, diambil yang lebih kecil, biaya 50.443.

Минимум по s ищем методом ломаных. Перебор с шагом 0,01 проверяет его в тесте, а условия Лагранжа я проверил отдельно вручную: множитель около 27,5, он положителен. Симплекс не подходит из-за нелинейности, а генетический алгоритм избыточен для одной переменной.

Minimum pada s dicari dengan metode garis patah. Pencarian menyeluruh dengan langkah 0,01 memeriksanya dalam uji, sedangkan kondisi Lagrange saya periksa terpisah secara manual: pengalinya sekitar 27,5 dan positif. Simpleks tidak cocok karena nonlinier, dan algoritma genetika berlebihan untuk satu variabel.

---

## Слайд 5. Алгоритм / Slide 5. Algoritma (≈ 30 с)

Схемы оформлены по ГОСТ 19.701-90. Слева — общая схема: ввод, проверка, метод ломаных, расчёт партии, округление, вывод.

Diagram disusun menurut GOST 19.701-90. Di kiri alur umum: masukan, pemeriksaan, metode garis patah, perhitungan partai, pembulatan, keluaran.

Справа — метод ломаных. На каждом шаге считаем лучшее значение и минимальную нижнюю оценку. Останавливаемся, когда разница не больше eps или исчерпан лимит итераций.

Di kanan metode garis patah. Pada tiap langkah dihitung nilai terbaik dan batas bawah minimum. Berhenti ketika selisihnya tidak lebih dari eps atau batas iterasi habis.

Справа график после пяти итераций: серая кривая — настоящая функция, красные точки — вычисленные значения, синяя ломаная — нижняя оценка. Настоящая кривая нигде не опускается ниже ломаной, это и есть гарантия. Таблица показывает, как сжимается разрыв B минус R: 2 665 на старте, 196 после пяти итераций, 0,5 на 175-й. Лучшее значение B почти не меняется после 25-й итерации, остальное время метод доказывает, что лучше найти нельзя.

Di kanan grafik setelah lima iterasi: kurva abu-abu adalah fungsi sebenarnya, titik merah nilai yang sudah dihitung, garis patah biru adalah batas bawah. Kurva sebenarnya tidak pernah turun di bawah garis patah, itulah jaminannya. Tabel menunjukkan bagaimana selisih B − R mengecil: 2.665 di awal, 196 setelah lima iterasi, 0,5 pada iterasi ke-175. Nilai terbaik B hampir tidak berubah setelah iterasi ke-25, sisa waktu metode membuktikan bahwa tidak ada yang lebih baik.

---

## Слайд 6. Взаимодействие / Slide 6. Interaksi (≈ 30 с)

Вот как всё связано в программе. Интерфейс читает данные, решатель проверяет их и запускает метод ломаных. Метод на каждой итерации вызывает модель, которая считает затраты для данного s вместе с оптимальной партией.

Beginilah semuanya terhubung dalam program. Antarmuka membaca data, pemecah memeriksanya dan menjalankan metode garis patah. Pada tiap iterasi metode memanggil model yang menghitung biaya untuk s tertentu beserta partai optimalnya.

Найденное s округляется вверх, Q вниз, и ограничения по складу и сервису проверяются заново. Независимые проверки — перебор в тесте и Лагранж — стоят отдельно от основной цепочки.

Nilai s yang ditemukan dibulatkan ke atas, Q ke bawah, dan batasan gudang serta layanan diperiksa lagi. Pemeriksaan independen, yaitu pencarian menyeluruh dalam uji dan Lagrange, berdiri terpisah dari rantai utama.

Внизу слева график сходимости: линия B падает почти сразу, линия R поднимается к ней снизу, и на итерации 175 они сходятся ближе чем на 0,5. Справа таблица сравнивает два подхода: ожидание даёт 50 443 рубля за 175 итераций, гарантированный результат — 53 786 за 9, потому что отрезок поиска начинается с 150, а не с 118,39.

Di kiri bawah grafik konvergensi: garis B turun hampir seketika, garis R naik ke arahnya dari bawah, dan pada iterasi 175 keduanya berjarak kurang dari 0,5. Di kanan tabel membandingkan dua pendekatan: nilai harapan memberi 50.443 rubel dalam 175 iterasi, hasil terjamin 53.786 dalam 9 iterasi, karena rentang pencarian dimulai dari 150, bukan 118,39.

---

## Слайд 7. Реализация / Slide 7. Implementasi (≈ 20 с)

Слева — реальный код метода ломаных, чуть больше десяти строк. Справа — настоящий вывод программы: непрерывное решение 120,53 и 379,47, целое решение 121 и 379, склад и сервис выполнены, 175 итераций, около одной сотой секунды.

Di kiri kode asli metode garis patah, sedikit lebih dari sepuluh baris. Di kanan keluaran program yang sebenarnya: solusi kontinu 120,53 dan 379,47, solusi bulat 121 dan 379, gudang dan layanan terpenuhi, 175 iterasi, sekitar seperseratus detik.

---

## Слайд 8. Итоги / Slide 8. Hasil (≈ 15 с)

Итог: точка перезаказа 121, партия 379, затраты 50 445 рублей в год. Гарантированный подход дороже на 3 343 рубля. Сильнее всего влияет стоимость хранения.

Hasilnya: titik pemesanan ulang 121, partai 379, biaya 50.445 rubel per tahun. Pendekatan terjamin lebih mahal 3.343 rubel. Pengaruh terbesar datang dari biaya penyimpanan.

Результат проверен перебором и одиннадцатью тестами. Модель ограничена одним товаром и случайным спросом без сезонности. Спасибо за внимание.

Hasil diverifikasi dengan pencarian menyeluruh dan sebelas uji. Model terbatas pada satu barang dan permintaan acak tanpa musiman. Terima kasih atas perhatiannya.
