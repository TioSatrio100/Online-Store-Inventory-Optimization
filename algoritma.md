# Алгоритм и модель: почему именно так / Algoritma dan model: mengapa begini

Документ расширяет слайды 3–6 презентации `presentation/index.html`: «Математическая модель», «Методы», «Алгоритм», «Как методы работают вместе». Разделы 13–15 — по слайдам 4, 5, 6, раздел 16 — как запустить программу. Под каждым русским абзацем дан перевод на индонезийский.
Dokumen ini memperluas slide 3–6 pada `presentation/index.html`: «Model matematika», «Metode», «Algoritma», «Cara metode bekerja bersama». Bagian 13–15 untuk slide 4, 5, 6, bagian 16 tentang cara menjalankan program. Di bawah setiap paragraf Rusia ada terjemahan Indonesia.

Все числа получены запуском программы на `data/input.json` или пересчитаны из формул `app/src/model.py`. K, h, p, V и L — допущения задачи, а не данные реального магазина.
Semua angka berasal dari menjalankan program pada `data/input.json` atau dihitung ulang dari rumus `app/src/model.py`. K, h, p, V, dan L adalah asumsi soal, bukan data toko nyata.

---

## 1. Что именно решается / Apa yang diselesaikan

Магазин решает две вещи: сколько штук заказывать за раз (партия Q) и при каком остатке оформлять заказ (точка перезаказа s). Две величины связаны. Чем больше Q, тем реже заказы, но выше запас и риск не уместиться на склад. Чем больше s, тем меньше дефицит, но выше стоимость хранения страхового запаса.

Toko memutuskan dua hal: berapa unit dipesan sekali (partai Q) dan pada sisa stok berapa pesanan dibuat (titik pemesanan ulang s). Keduanya berkaitan. Makin besar Q, makin jarang pesanan, tetapi stok makin tinggi dan risiko tidak muat di gudang naik. Makin besar s, makin kecil kekurangan, tetapi biaya menyimpan stok pengaman naik.

Поэтому нельзя выбрать Q и s по отдельности. Нужна одна функция, которая учитывает обе величины сразу, и ограничения, которые их связывают.

Karena itu Q dan s tidak bisa dipilih terpisah. Dibutuhkan satu fungsi yang memperhitungkan keduanya sekaligus, dan batasan yang menghubungkan keduanya.

---

## 2. Исходные величины / Besaran dasar

| Обозначение | Значение | Смысл / Arti |
|---|---:|---|
| d | 20 шт./день | средний дневной спрос / permintaan harian rata-rata |
| σ_d | 5 шт./день | стандартное отклонение дневного спроса / simpangan baku harian |
| L | 5 дней | срок поставки / waktu pengiriman |
| D = 365·d | 7300 шт./год | годовой спрос / permintaan tahunan |
| μ = d·L | 100 шт. | средний спрос за срок поставки / permintaan rata-rata selama pengiriman |
| σ = σ_d·√L | 11,18 шт. | стандартное отклонение спроса за поставку / simpangan baku selama pengiriman |
| K | 1500 руб. | стоимость одного заказа / biaya satu pesanan |
| h | 100 руб./шт. в год | хранение одной штуки / biaya simpan per unit per tahun |
| p | 200 руб./шт. | потери от одной недостающей штуки / kerugian per unit kekurangan |
| V | 400 шт. | вместимость склада / kapasitas gudang |

Спрос за срок поставки считается суммой пяти независимых дней. Среднее складывается: 5 раз по 20 даёт 100. Дисперсия тоже складывается, поэтому стандартное отклонение растёт как корень из 5, а не в 5 раз: 5 умножить на корень из 5 даёт 11,18.

Permintaan selama pengiriman dihitung sebagai jumlah lima hari yang saling bebas. Rata-ratanya dijumlahkan: 5 kali 20 menjadi 100. Variansnya juga dijumlahkan, sehingga simpangan baku tumbuh sebagai akar 5, bukan 5 kali: 5 kali akar 5 menjadi 11,18.

---

## 3. Модель: целевая функция / Model: fungsi tujuan

$$F(Q,s)=K\frac{D}{Q}+h\left(\frac Q2+s-\mu\right)+p\frac{D}{Q}\,n(s)\to\min$$

Затраты в рублях в год складываются из трёх частей. Рассмотрим каждую и то, откуда она берётся.

Biaya dalam rubel per tahun terdiri dari tiga bagian. Mari kita lihat masing-masing dan dari mana asalnya.

### 3.1. Заказы: K·D/Q / Pemesanan

В год нужно закупить D штук. Если брать по Q штук, заказов будет D/Q, и каждый стоит K. При Q равном 379,47 это 19,2 заказа и 28 856 рублей в год. Это слагаемое убывает с ростом Q: вдвое большая партия вдвое сократит число заказов.

Dalam setahun perlu dibeli D unit. Jika diambil Q unit sekali pesan, jumlah pesanan D/Q, dan masing-masing berbiaya K. Pada Q = 379,47 itu 19,2 pesanan dan 28.856 rubel per tahun. Suku ini turun saat Q membesar: partai dua kali lebih besar memangkas jumlah pesanan separuhnya.

### 3.2. Хранение: h·(Q/2 + s − μ) / Penyimpanan

Запас убывает с постоянной скоростью, как пила на графике цикла. Сразу после поставки он максимален, перед поставкой минимален, и между ними он в среднем равен половине партии. К этому добавляется страховой запас s минус μ: именно столько остаётся в среднем к приходу заказа.

Stok turun dengan laju tetap, seperti gigi gergaji pada grafik siklus. Tepat setelah pengiriman stok maksimum, sebelum pengiriman minimum, dan di antaranya rata-rata setengah partai. Ditambah stok pengaman s − μ: itulah yang rata-rata tersisa ketika pesanan tiba.

При Q равном 379,47 и s равном 120,53 средний запас — 189,7 плюс 20,5, то есть около 210 штук, и хранение стоит 21 027 рублей в год. Это слагаемое растёт с Q и с s.

Pada Q = 379,47 dan s = 120,53 stok rata-rata 189,7 + 20,5, sekitar 210 unit, dan penyimpanan berbiaya 21.027 rubel per tahun. Suku ini naik bersama Q dan s.

Здесь есть приближение. Мы считаем, что страховой запас всегда равен s минус μ, хотя на самом деле он случаен: иногда спрос выше среднего и запас уходит в ноль, иногда ниже. Для небольшой ожидаемой нехватки (0,146 штуки за цикл) ошибка мала, но это упрощение, и о нём честно сказано в выводах.

Di sini ada pendekatan. Kita menganggap stok pengaman selalu s − μ, padahal sebenarnya acak: kadang permintaan di atas rata-rata dan stok habis, kadang di bawahnya. Untuk kekurangan yang diharapkan kecil (0,146 unit per siklus) galatnya kecil, tetapi ini penyederhanaan, dan hal itu dinyatakan jujur di kesimpulan.

### 3.3. Дефицит: p·(D/Q)·n(s) / Kekurangan stok

В каждом цикле есть шанс, что спрос за поставку превысит s, и не хватит n(s) штук. Каждая недостающая штука стоит p. Умножаем на число циклов D/Q. При s равном 120,53 ожидаемая нехватка 0,146 штуки за цикл, и это даёт 560 рублей в год.

Pada setiap siklus ada peluang bahwa permintaan selama pengiriman melebihi s, dan kekurangan n(s) unit. Setiap unit kekurangan berharga p. Dikalikan jumlah siklus D/Q. Pada s = 120,53 kekurangan yang diharapkan 0,146 unit per siklus, dan itu memberi 560 rubel per tahun.

Эта часть убывает с ростом s: чем выше точка перезаказа, тем реже спрос её превышает.

Bagian ini turun saat s naik: makin tinggi titik pemesanan ulang, makin jarang permintaan melampauinya.

### 3.4. Ожидаемая нехватка n(s) / Kekurangan yang diharapkan n(s)

$$n(s)=\sigma\,[\varphi(z)-z\,(1-\Phi(z))],\qquad z=\frac{s-\mu}{\sigma}$$

Это стандартная формула для нормального распределения: ожидаемая часть спроса, которая превышает s. Здесь φ — плотность, Φ — функция распределения стандартного нормального закона. В коде это функция `shortage`.

Ini rumus baku untuk distribusi normal: bagian permintaan yang diharapkan melebihi s. Di sini φ adalah kerapatan dan Φ fungsi distribusi normal baku. Dalam kode itu adalah fungsi `shortage`.

Пример при s равном 120,53. Параметр z равен 20,53 делить на 11,18, то есть 1,84. Вероятность, что спрос не превысит s, равна Φ(z) примерно 0,967, а хвост 1 минус Φ равен 0,033. Значит, примерно в трёх циклах из ста возникает дефицит, и в среднем он составляет 0,146 штуки на цикл.

Contoh pada s = 120,53. Nilai z adalah 20,53 dibagi 11,18, yaitu 1,84. Peluang permintaan tidak melebihi s adalah Φ(z) sekitar 0,967, dan ekor 1 − Φ adalah 0,033. Artinya sekitar tiga dari seratus siklus terjadi kekurangan, dan rata-ratanya 0,146 unit per siklus.

---

## 4. Модель: ограничения / Model: batasan

| № | Ограничение | Формула | Откуда |
|---|---|---|---|
| 1 | Склад | Q + s − μ ≤ V | пик запаса не выше склада |
| 2 | Сервис 95 % | s ≥ μ + 1,6449·σ ≈ 118,39 | вероятность не остаться без товара |
| 3 | Партия | 0 < Q ≤ V | физический смысл |
| 4 | Перезаказ | s ≤ 200 | верхняя граница поиска |

**Склад.** Пик запаса наступает сразу после поставки. Перед поставкой остаётся в среднем s минус μ, и приходит Q. Пик равен Q плюс s минус μ и не должен превышать V. Отсюда Q не больше V плюс μ минус s, то есть 500 минус s. Ограничение мягкое: оно считается по среднему спросу, а не по самому неудачному случаю.

**Gudang.** Puncak stok terjadi tepat setelah pengiriman. Sebelum pengiriman rata-rata tersisa s − μ, lalu datang Q. Puncaknya Q + s − μ dan tidak boleh melebihi V. Dari sini Q ≤ V + μ − s, yaitu 500 − s. Batasan ini lunak: dihitung dengan permintaan rata-rata, bukan kasus terburuk.

**Сервис.** Условие «не менее 95 % циклов без дефицита» означает Φ(z) не меньше 0,95. Квантиль для 0,95 равен 1,6449, поэтому s не меньше 100 плюс 1,6449 на 11,18, то есть 118,39. При s равном 121 вероятность без дефицита примерно 0,970.

**Layanan.** Syarat «minimal 95 % siklus tanpa kekurangan» berarti Φ(z) tidak kurang dari 0,95. Kuantil untuk 0,95 adalah 1,6449, sehingga s minimal 100 + 1,6449 × 11,18 = 118,39. Pada s = 121 peluang tanpa kekurangan sekitar 0,970.

**Два подхода к случайности.** Основной подход — математическое ожидание: заказы повторяются много раз в год, распределение известно, и мы минимизируем средние затраты. Для сравнения есть «гарантированный результат»: берём худший случай, спрос 30 штук в день, и требуем s не меньше 30 умножить на 5, то есть 150. Он надёжнее, но дороже: 53 786 против 50 443 рублей.

**Dua pendekatan terhadap keacakan.** Pendekatan utama adalah nilai harapan: pesanan berulang berkali-kali dalam setahun, distribusinya diketahui, dan kita meminimalkan biaya rata-rata. Sebagai pembanding ada «hasil terjamin»: diambil kasus terburuk, permintaan 30 unit per hari, dan s minimal 30 × 5 = 150. Lebih aman, tetapi lebih mahal: 53.786 lawan 50.443 rubel.

---

## 5. Почему выбрана именно такая формула / Mengapa rumus ini yang dipilih

**Это обобщение классической модели.** Если убрать дефицит и склад, остаётся формула Уилсона: Q равно корню из 2KD/h, то есть 468 штук. Наша функция добавляет к ней два реальных фактора: случайный спрос (через n(s)) и ограниченный склад. Классическая формула сама по себе не отвечает на вопрос о страховом запасе и не знает про склад.

**Ini adalah perluasan model klasik.** Jika dihilangkan kekurangan dan gudang, tersisa rumus Wilson: Q = akar dari 2KD/h, yaitu 468 unit. Fungsi kita menambahkan dua faktor nyata: permintaan acak (lewat n(s)) dan gudang terbatas. Rumus klasik sendiri tidak menjawab soal stok pengaman dan tidak mengenal gudang.

**Нормальное распределение.** Мы выбрали его потому, что спрос за пять дней складывается из пяти независимых дней, и по центральной предельной теореме сумма близка к нормальной. Для него нехватка выражается замкнутой формулой, а не интегралом. Это допущение: в задаче оно принято, но реальный спрос нужно проверять. Условие применимости: среднее заметно больше отклонения (здесь 20 против 5).

**Distribusi normal.** Dipilih karena permintaan lima hari adalah jumlah lima hari yang saling bebas, dan menurut teorema limit pusat jumlahnya mendekati normal. Untuknya kekurangan dinyatakan dengan rumus tertutup, bukan integral. Ini asumsi: dalam soal diterima, tetapi permintaan nyata perlu diuji. Syarat penerapannya: rata-rata jauh lebih besar dari simpangan (di sini 20 lawan 5).

**Математическое ожидание затрат.** Заказы повторяются много раз в год, поэтому усреднение оправдано. Минимизировать средние затраты естественно, когда ошибка в одном цикле компенсируется другими.

**Nilai harapan biaya.** Pesanan berulang berkali-kali dalam setahun, sehingga perataan beralasan. Meminimalkan biaya rata-rata wajar ketika galat pada satu siklus dikompensasi siklus lain.

---

## 6. Как задача сводится к одной переменной / Bagaimana masalah menjadi satu variabel

Прежде чем искать минимум, упрощаем. Для фиксированного s функция F зависит только от Q, и лучшую партию можно записать сразу:

$$Q^*(s)=\sqrt{\frac{2D\,(K+p\,n(s))}{h}}$$

Это формула Уилсона, в которой стоимость заказа увеличена на ожидаемые потери от дефицита. При s равном 120,53 она даёт 472,5 штуки.

Ini rumus Wilson di mana biaya pesan ditambah kerugian kekurangan yang diharapkan. Pada s = 120,53 ia memberi 472,5 unit.

Но 472,5 нарушает склад: пик был бы 472,5 плюс 20,5, то есть примерно 493 штуки при складе 400. Поэтому партию ограничиваем: Q(s) равна меньшему из Q*(s), 500 минус s и 400. На оптимуме действует 500 минус s, то есть 379,47. Ограничение склада активно.

Tetapi 472,5 melanggar gudang: puncaknya 472,5 + 20,5, sekitar 493 unit pada gudang 400. Karena itu partai dibatasi: Q(s) adalah yang terkecil dari Q*(s), 500 − s, dan 400. Pada optimum yang berlaku 500 − s, yaitu 379,47. Batasan gudang aktif.

После этого остаётся функция одной переменной:

$$\psi(s)=F\bigl(Q(s),\,s\bigr),\qquad s\in[118{,}39;\;200]$$

В коде это внутренняя функция `f(s)` в `solve`. Задача из двух переменных стала задачей на отрезке.

Setelah itu tersisa fungsi satu variabel. Dalam kode itu fungsi dalam `f(s)` di `solve`. Masalah dua variabel menjadi masalah pada sebuah rentang.

---

## 7. Почему выбран метод ломаных / Mengapa metode garis patah dipilih

Свойства задачи определяют метод. Рассмотрим каждый кандидат и причину отказа или выбора.

Sifat masalah menentukan metode. Berikut tiap kandidat dan alasan ditolak atau dipilih.

| Метод | Подходит? | Причина |
|---|---|---|
| Симплекс-метод | нет | целевая функция нелинейна: есть n(s), D/Q |
| Динамическое программирование (Беллман) | не нужно | задача одноэтапная, нет последовательности решений |
| Генетический алгоритм, имитация отжига | избыточно | одна переменная после сведения; эти методы дают случайный результат |
| Градиентный спуск | рискованно | нужна производная и хорошая начальная точка; ограничение склада создаёт излом |
| Перебор по сетке | годится как проверка | точность зависит от шага; не даёт гарантии оценки |
| **Метод ломаных** | **да** | **глобальный поиск на отрезке с гарантированной оценкой ошибки** |

| Metode | Cocok? | Alasan |
|---|---|---|
| Simpleks | tidak | fungsi tujuan nonlinier: ada n(s) dan D/Q |
| Pemrograman dinamis (Bellman) | tidak perlu | masalah satu tahap, tidak ada urutan keputusan |
| Algoritma genetika, simulated annealing | berlebihan | satu variabel setelah disederhanakan; hasilnya acak |
| Penurunan gradien | berisiko | perlu turunan dan titik awal yang baik; batasan gudang membuat patahan |
| Pencarian pada grid | cocok untuk pemeriksaan | ketelitian bergantung pada langkah; tanpa jaminan galat |
| **Metode garis patah** | **ya** | **pencarian global pada rentang dengan batas galat terjamin** |

**Главное преимущество метода ломаных** — он ищет глобальный минимум и сам сообщает, когда остановиться. Остановка по условию «лучшее значение минус нижняя оценка не больше eps» гарантирует, что мы отличаемся от настоящего минимума не больше чем на eps, то есть на 0,5 рубля. Градиентный метод такой гарантии не даёт, а случайные методы дают другой результат при каждом запуске.

**Keunggulan utama metode garis patah** adalah ia mencari minimum global dan sendiri menyatakan kapan berhenti. Penghentian dengan syarat «nilai terbaik dikurangi batas bawah tidak lebih dari eps» menjamin kita berbeda dari minimum sebenarnya paling banyak eps, yaitu 0,5 rubel. Metode gradien tidak memberi jaminan itu, dan metode acak memberi hasil berbeda tiap kali dijalankan.

**Детерминированность.** Алгоритм не использует случайных чисел, поэтому параметр seed не нужен, а результат воспроизводим. Это важно для проверки и тестов.

**Determinisme.** Algoritma tidak memakai bilangan acak, sehingga parameter seed tidak diperlukan dan hasilnya dapat direproduksi. Ini penting untuk pemeriksaan dan uji.

**Честно об избыточности.** Для гладкой функции одной переменной простой перебор дал бы тот же ответ, и это зафиксировано в заключении. Метод ломаных выбран потому, что он даёт доказуемую оценку ошибки и соответствует курсу, а не потому, что без него нельзя обойтись.

**Jujur soal kelebihan.** Untuk fungsi mulus satu variabel, pencarian biasa akan memberi jawaban yang sama, dan hal itu dicatat di kesimpulan. Metode garis patah dipilih karena memberi batas galat yang terbukti dan sesuai dengan mata kuliah, bukan karena tanpanya mustahil.

---

## 8. Как работает метод ломаных / Cara kerja metode garis patah

Идея. Если известно, что функция не может расти или падать быстрее, чем с наклоном L (константа Липшица), то по двум вычисленным точкам можно построить нижнюю оценку функции между ними. Она состоит из двух наклонных прямых и образует «ломаную» с острым минимумом.

Gagasannya. Jika diketahui bahwa fungsi tidak bisa naik atau turun lebih cepat dari kemiringan L (konstanta Lipschitz), maka dari dua titik yang sudah dihitung bisa dibuat batas bawah fungsi di antaranya. Ia terdiri dari dua garis miring dan membentuk «garis patah» dengan minimum yang runcing.

Алгоритм повторяет четыре шага:

1. Вычислить f в концах отрезка: s равное 118,39 и s равное 200.
2. Для каждой пары соседних точек найти нижнюю точку ломаной.
3. Выбрать пару с самой низкой оценкой R и вычислить f в её минимуме.
4. Если лучшее значение B минус R не больше eps, остановиться. Иначе добавить точку и повторить.

Algoritmanya mengulang empat langkah:

1. Hitung f di ujung rentang: s = 118,39 dan s = 200.
2. Untuk setiap pasangan titik bersebelahan, cari titik terendah garis patahnya.
3. Pilih pasangan dengan batas bawah R paling rendah dan hitung f di titik minimumnya.
4. Jika nilai terbaik B dikurangi R tidak lebih dari eps, berhenti. Jika tidak, tambahkan titik dan ulangi.

Первая итерация на наших данных: B равно 50 507, R равно 47 843, разница 2 665 намного больше 0,5. Новая точка 131,71 с затратами 51 348. Разница уменьшается, и после 175 итераций становится не больше 0,5, а найденное s равно 120,53.

Iterasi pertama pada data kita: B = 50.507, R = 47.843, selisih 2.665 jauh lebih besar dari 0,5. Titik baru 131,71 dengan biaya 51.348. Selisih mengecil, dan setelah 175 iterasi menjadi tidak lebih dari 0,5, dengan s yang ditemukan 120,53.

### Константа Липшица / Konstanta Lipschitz

Это единственный параметр, от которого зависит корректность. Наибольший наклон ψ на отрезке мы посчитали численно по сетке из 4000 точек:

| h | p | Наибольший наклон | L |
|---|---|---:|---|
| 100 | 200 (базовый) | 171,7 | 200 |
| 50 | 200 | 146,7 | 200 |
| 100 | 100 | 171,7 | 200 |
| 200 | 200 | 221,7 | 500 |
| 100 | 400 | 252,0 | 500 |

Ini satu-satunya parameter yang menentukan kebenaran. Kemiringan terbesar ψ pada rentang kami hitung numerik dengan grid 4000 titik:

| h | p | Kemiringan terbesar | L |
|---|---|---:|---|
| 100 | 200 (dasar) | 171,7 | 200 |
| 50 | 200 | 146,7 | 200 |
| 100 | 100 | 171,7 | 200 |
| 200 | 200 | 221,7 | 500 |
| 100 | 400 | 252,0 | 500 |

На базовых данных наклон не превышает 172, поэтому L равное 200 достаточно. При h равном 200 или p равном 400 наклон превышает 200, и L нужно поднять: поэтому в README и тестах для таких случаев берётся 500. Если L занижена, нижняя оценка становится неверной, и метод может пропустить минимум.

Pada data dasar kemiringan tidak melebihi 172, jadi L = 200 cukup. Pada h = 200 atau p = 400 kemiringan melebihi 200, dan L harus dinaikkan: karena itu di README dan uji untuk kasus tersebut dipakai 500. Jika L terlalu kecil, batas bawah menjadi salah dan metode bisa melewatkan minimum.

Замечание о цене надёжности. Чем больше L, тем «острее» оценка и тем больше итераций нужно. Поэтому выбирается не слишком большое значение, но с запасом над наибольшим наклоном.

Catatan tentang harga keandalan. Makin besar L, makin «longgar» batas bawahnya dan makin banyak iterasi dibutuhkan. Karena itu dipilih nilai yang tidak terlalu besar, tetapi punya cadangan di atas kemiringan terbesar.

---

## 9. Проверка результата / Verifikasi hasil

Мы не полагаемся только на метод ломаных, а проверяем результат тремя способами.

Kita tidak hanya bergantung pada metode garis patah, tetapi memeriksa hasilnya dengan tiga cara.

**1. Перебор.** Тест `test_matches_brute_force` перебирает s с шагом 0,01 от нижней границы до 200 и сравнивает минимум с результатом метода. Допуск — один рубль. Тест проходит.

**1. Pencarian menyeluruh.** Uji `test_matches_brute_force` menelusuri s dengan langkah 0,01 dari batas bawah sampai 200 dan membandingkan minimumnya dengan hasil metode. Toleransinya satu rubel. Uji lulus.

**2. Ручной пример.** Тест `test_manual_example` проверяет саму формулу затрат: при Q равном 300 и s равном 120 она даёт 54 299 рублей, как посчитано вручную.

**2. Contoh manual.** Uji `test_manual_example` memeriksa rumus biayanya sendiri: pada Q = 300 dan s = 120 hasilnya 54.299 rubel, sesuai perhitungan manual.

**3. Условия Лагранжа.** При активном ограничении Q плюс s равно 500 функция Лагранжа даёт два уравнения. Мы подставили найденное решение в оба:

| Уравнение | Значение λ |
|---|---:|
| по Q: D(K + p·n)/Q² − h/2 | 27,52 |
| по s: p·D/Q·(1 − Φ) − h | 27,50 |

Эти два числа совпадают с точностью до погрешности метода, и λ положительно. Это подтверждает, что точка действительно оптимальна на границе склада.

**3. Kondisi Lagrange.** Pada batasan aktif Q + s = 500, fungsi Lagrange memberi dua persamaan. Kami memasukkan solusi yang ditemukan ke keduanya:

| Persamaan | Nilai λ |
|---|---:|
| terhadap Q: D(K + p·n)/Q² − h/2 | 27,52 |
| terhadap s: p·D/Q·(1 − Φ) − h | 27,50 |

Dua angka ini sama sampai batas galat metode, dan λ positif. Itu menegaskan bahwa titiknya memang optimal pada batas gudang.

Смысл λ равного 27,5: это цена одной дополнительной штуки склада. Мы проверили прямо: при складе 401 вместо 400 затраты падают с 50 442,76 до 50 415,44, то есть на 27,3 рубля в год. Это совпадает с λ.

Arti λ = 27,5: itulah harga satu unit tambahan gudang. Kami memeriksanya langsung: dengan gudang 401, bukan 400, biaya turun dari 50.442,76 menjadi 50.415,44, yaitu 27,3 rubel per tahun. Ini sesuai dengan λ.

**Важная оговорка.** Проверка по Лагранжу выполнена отдельным расчётом, она не входит в программу и не покрыта тестами. В коде нет функции, которая её считает. Если нужно утверждать, что программа проверяет условия Лагранжа, функцию и тест надо добавить.

**Catatan penting.** Pemeriksaan Lagrange dilakukan dengan perhitungan terpisah, tidak termasuk dalam program, dan tidak tercakup uji. Dalam kode tidak ada fungsi yang menghitungnya. Jika ingin menyatakan bahwa program memeriksa kondisi Lagrange, fungsi dan ujinya harus ditambahkan.

---

## 10. Округление и итог / Pembulatan dan hasil

Непрерывное решение: s равно 120,53, Q равно 379,47, затраты 50 443. Но заказывать нужно целое число штук, поэтому s округляется вверх до 121, а Q вниз до 379.

Solusi kontinu: s = 120,53, Q = 379,47, biaya 50.443. Tetapi pesanan harus bilangan bulat unit, sehingga s dibulatkan ke atas menjadi 121 dan Q ke bawah menjadi 379.

Направления выбраны так, чтобы не нарушить ограничения: s вверх сохраняет требование сервиса, Q вниз сохраняет склад. Проверка: 379 плюс 121 минус 100 равно 400, не больше 400; 121 не меньше 118,39. Затраты целого решения — 50 445 рублей в год, примерно на 2,7 рубля больше непрерывного.

Arah pembulatan dipilih agar batasan tidak dilanggar: s ke atas menjaga syarat layanan, Q ke bawah menjaga gudang. Pemeriksaan: 379 + 121 − 100 = 400, tidak lebih dari 400; 121 tidak kurang dari 118,39. Biaya solusi bulat 50.445 rubel per tahun, sekitar 2,7 rubel lebih tinggi dari solusi kontinu.

---

## 11. Чувствительность / Sensitivitas

| h | p | s | Q | Затраты, руб./год | Что происходит |
|---|---|---:|---:|---:|---|
| 50 | 200 | 121,6 | 378,4 | 39 916 | хранение дешевле, склад всё ещё активен |
| 100 | 200 | 120,5 | 379,5 | 50 443 | базовый вариант |
| 200 | 200 | 118,8 | 335,5 | 70 878 | хранение дорогое, склад перестаёт быть активным |
| 100 | 100 | 118,4 | 381,6 | 50 061 | дефицит дёшев, активен сервис |
| 100 | 400 | 123,8 | 376,2 | 50 815 | дефицит дорог, s растёт |

| h | p | s | Q | Biaya, rubel/tahun | Yang terjadi |
|---|---|---:|---:|---:|---|
| 50 | 200 | 121,6 | 378,4 | 39.916 | simpan lebih murah, gudang masih aktif |
| 100 | 200 | 120,5 | 379,5 | 50.443 | kasus dasar |
| 200 | 200 | 118,8 | 335,5 | 70.878 | simpan mahal, gudang tidak lagi aktif |
| 100 | 100 | 118,4 | 381,6 | 50.061 | kekurangan murah, batasan layanan aktif |
| 100 | 400 | 123,8 | 376,2 | 50.815 | kekurangan mahal, s naik |

Сильнее всего на затраты влияет стоимость хранения h: при удвоении затраты растут с 50 443 до 70 878. Потери от дефицита p меняют результат слабо, потому что ожидаемая нехватка мала: 0,146 штуки за цикл.

Biaya penyimpanan h paling berpengaruh pada biaya: saat dilipatduakan, biaya naik dari 50.443 menjadi 70.878. Kerugian kekurangan p hanya sedikit mengubah hasil, karena kekurangan yang diharapkan kecil: 0,146 unit per siklus.

---

## 12. Ограничения модели / Keterbatasan model

- Один товар, спрос независим по дням, без сезонности, срок поставки постоянен.
- Нормальное приближение спроса: оно разумно, когда среднее заметно больше отклонения (20 против 5), и требует проверки на реальных данных.
- Хранение страхового запаса считается как s минус μ, это приближение.
- Склад проверяется по среднему спросу, а не по худшему случаю.
- Параметры K, h, p, V, L — допущения задачи. Результат показывает метод, а не рекомендацию для конкретного магазина.
- Условия Лагранжа проверены отдельно и не входят в программу.

- Satu barang, permintaan antarhari saling bebas, tanpa musiman, waktu pengiriman tetap.
- Pendekatan normal untuk permintaan: masuk akal bila rata-rata jauh lebih besar dari simpangan (20 lawan 5), dan perlu diuji pada data nyata.
- Penyimpanan stok pengaman dihitung sebagai s − μ, itu pendekatan.
- Gudang diperiksa dengan permintaan rata-rata, bukan kasus terburuk.
- Parameter K, h, p, V, L adalah asumsi soal. Hasilnya menunjukkan metode, bukan rekomendasi untuk toko tertentu.
- Kondisi Lagrange diperiksa terpisah dan tidak termasuk dalam program.

---

## 13. Слайд 4 «Методы решения» подробно / Slide 4 «Metode penyelesaian» secara rinci

Слайд говорит, что делать, прежде чем запускать метод: понять, какую партию Q брать при каждом s, и только потом искать лучшее s. Левая колонка слайда — это шаги сведения, правая — какой метод за что отвечает.

Slide ini menjelaskan apa yang dilakukan sebelum metode dijalankan: memahami partai Q mana yang diambil untuk setiap s, baru kemudian mencari s terbaik. Kolom kiri slide adalah langkah penyederhanaan, kolom kanan adalah metode mana bertugas apa.

### 13.1. Четыре тезиса левой колонки / Empat butir kolom kiri

| Тезис слайда | Что за ним стоит | Число |
|---|---|---|
| Без склада Q ≈ 472 | формула Уилсона с поправкой на дефицит, `Q*(s)` | 472,5 при s = 120,53 |
| Ограничение склада активно | `Q*` даёт пик 493 > 400, значит берётся меньшее | Q = 500 − s |
| Одна переменная s | Q больше не свободна, она выражена через s | задача на отрезке |
| Q(s) = min(Q*(s), 500 − s, 400) | три верхние границы, действует наименьшая | в коде `best_q` |

| Butir di slide | Isinya | Angka |
|---|---|---|
| Tanpa gudang Q ≈ 472 | rumus Wilson dengan koreksi kekurangan, `Q*(s)` | 472,5 pada s = 120,53 |
| Batasan gudang aktif | `Q*` memberi puncak 493 > 400, jadi diambil yang lebih kecil | Q = 500 − s |
| Satu variabel s | Q tidak lagi bebas, ia dinyatakan lewat s | masalah pada rentang |
| Q(s) = min(Q*(s), 500 − s, 400) | tiga batas atas, yang berlaku yang terkecil | di kode `best_q` |

Таблица значений показывает, почему «500 − s» побеждает. Рассчитано по `model.py`:

Tabel nilai menunjukkan mengapa «500 − s» menang. Dihitung dari `model.py`:

| s | Q*(s) | 500 − s | Q(s) = min | F(Q(s), s), руб./год |
|---:|---:|---:|---:|---:|
| 118,39 (нижняя граница) | 475,2 | 381,6 | 381,6 | 50 507 |
| 120,53 (оптимум) | 472,5 | 379,5 | 379,5 | 50 443 |
| 150 | 468,0 | 350,0 | 350,0 | 53 786 |
| 200 (верхняя граница) | 468,0 | 300,0 | 300,0 | 61 500 |

Везде на отрезке `Q*(s)` больше `500 − s`, поэтому действует склад. Ограничение «400» из `min` никогда не срабатывает: s не ниже μ = 100, поэтому 500 − s не больше 400 при любых допустимых s. Это страховка, а не рабочая граница.

Di seluruh rentang `Q*(s)` lebih besar dari `500 − s`, sehingga gudang yang berlaku. Batas «400» dalam `min` tidak pernah aktif: s tidak kurang dari μ = 100, sehingga 500 − s tidak lebih dari 400 untuk semua s yang diizinkan. Itu pengaman, bukan batas yang bekerja.

Итог: Q — не вторая неизвестная, а функция от s. Метод ломаных работает с `f(s) = F(Q(s), s)`, одной переменной на отрезке [118,39; 200].

Hasilnya: Q bukan variabel kedua, melainkan fungsi dari s. Metode garis patah bekerja dengan `f(s) = F(Q(s), s)`, satu variabel pada rentang [118,39; 200].

### 13.2. Таблица справа: роли методов / Tabel kanan: peran metode

| Метод | Роль на слайде | Где в проекте |
|---|---|---|
| Метод ломаных | находит s* и сообщает, что ошибка не больше eps | `solver.broken_lines`, запускается всегда |
| Перебор, шаг 0,01 | независимая проверка | `test_matches_brute_force`, только в тестах |
| Условия Лагранжа | проверка, что граница склада действительно оптимальна: λ ≈ 27,5 > 0 | отдельный расчёт, в программе нет |

| Metode | Peran di slide | Di mana dalam proyek |
|---|---|---|
| Metode garis patah | menemukan s* dan menyatakan galat tidak lebih dari eps | `solver.broken_lines`, selalu dijalankan |
| Pencarian langkah 0,01 | pemeriksaan independen | `test_matches_brute_force`, hanya di uji |
| Kondisi Lagrange | memeriksa bahwa batas gudang memang optimal: λ ≈ 27,5 > 0 | perhitungan terpisah, tidak ada di program |

**Что сказать, если спросят: почему не симплекс, Беллман, ГА и SA.** Симплекс решает линейные задачи, а здесь есть D/Q и n(s). Беллман нужен для многоэтапных решений, здесь один этап. ГА и SA для одной переменной избыточны и дают разный результат при каждом запуске. Подробная таблица — в разделе 7.

**Jawaban jika ditanya: mengapa bukan simpleks, Bellman, GA, dan SA.** Simpleks menyelesaikan masalah linier, sedangkan di sini ada D/Q dan n(s). Bellman dipakai untuk keputusan bertahap, di sini hanya satu tahap. GA dan SA berlebihan untuk satu variabel dan memberi hasil berbeda tiap dijalankan. Tabel rinci ada di bagian 7.

### 13.3. Рисунки и таблицы к слайду 4 / Gambar dan tabel untuk slide 4

**Рисунок 1. Q*(s), 500 − s и итоговая Q(s).** Построен программой `app/src/plot_algoritma.py` по формулам `model.py`. Кривая Уилсона всегда выше линии склада, поэтому пунктир Q(s) идёт по линии склада.

**Gambar 1. Q*(s), 500 − s, dan Q(s) akhir.** Dibuat oleh `app/src/plot_algoritma.py` dari rumus `model.py`. Kurva Wilson selalu di atas garis gudang, sehingga garis putus Q(s) mengikuti garis gudang.

![Q*(s), 500 − s и Q(s)](docs/images/slide4_q_vs_s.png)

**Рисунок 2. Условие Лагранжа на границе.** Иллюстрация общей идеи, не наши данные: в оптимуме линия уровня целевой функции касается границы ограничения, и градиенты параллельны. В нашей задаче граница — склад Q + s = 500. Источник: Wikimedia Commons, файл `LagrangeMultipliers2D.svg`, общественное достояние.

**Gambar 2. Kondisi Lagrange di batas.** Ilustrasi ide umum, bukan data kita: pada optimum, garis tingkat fungsi tujuan menyinggung batas pembatas, dan gradiennya sejajar. Pada soal kita batasnya adalah gudang Q + s = 500. Sumber: Wikimedia Commons, berkas `LagrangeMultipliers2D.svg`, domain publik.

![Множители Лагранжа, 2D](docs/images/lagrange_multipliers_2d.svg)

**Таблица. Что даёт один дополнительный объём склада.** Цена ограничения, λ ≈ 27,5 руб. за штуку в год (раздел 9).

**Tabel. Manfaat satu unit tambahan gudang.** Harga batasan, λ ≈ 27,5 rubel per unit per tahun (bagian 9).

| Склад V / Gudang V | F, руб./год | Разница / Selisih |
|---:|---:|---:|
| 400 | 50 442,76 | — |
| 401 | 50 415,44 | −27,3 |

**Таблица. Выбор метода по свойствам задачи.** Краткая версия таблицы из раздела 7.

**Tabel. Memilih metode menurut sifat masalah.** Versi singkat tabel di bagian 7.

| Свойство задачи / Sifat masalah | Следствие / Akibat | Метод / Metode |
|---|---|---|
| нелинейная F / F nonlinier | симплекс не годится / simpleks tidak cocok | — |
| один этап / satu tahap | Беллман не нужен / Bellman tidak perlu | — |
| одна переменная s / satu variabel s | ГА и SA избыточны / GA dan SA berlebihan | — |
| нужна оценка ошибки / perlu batas galat | детерминированный глобальный поиск / pencarian global deterministik | ломаные / garis patah |
| нужна независимая проверка / perlu pemeriksaan independen | сетка 0,01; множитель λ / grid 0,01; pengali λ | перебор, Лагранж / grid, Lagrange |

---

## 14. Слайд 5 «Алгоритм, ГОСТ 19.701-90» подробно / Slide 5 «Algoritma, GOST 19.701-90» secara rinci

На слайде две схемы (`docs/diagrams/main.drawio`, `broken_lines.drawio`) и поясняющий текст. Схемы оформлены по ГОСТ 19.701-90: овал — начало и конец, параллелограмм — ввод и вывод, ромб — условие, прямоугольник — действие, прямоугольник с двойными боковыми линиями — предопределённый процесс, то есть вызов другой схемы.

Pada slide ada dua diagram (`docs/diagrams/main.drawio`, `broken_lines.drawio`) dan teks penjelas. Diagram disusun menurut GOST 19.701-90: oval berarti awal dan akhir, jajar genjang masukan dan keluaran, belah ketupat kondisi, persegi panjang tindakan, persegi panjang dengan garis ganda di sisi adalah proses terdefinisi, yaitu pemanggilan diagram lain.

### 14.1. Общая схема (слева) / Diagram umum (kiri)

| Блок | Что происходит | Где в коде |
|---|---|---|
| Ввод параметров | чтение JSON, `--approach` | `cli.main` |
| Входные данные верны? | нет — вывод ошибки и код 1 | `solver.validate`, `except` в `cli.main` |
| Вычисление нижней границы s | `lower_s`: 118,39 или 150 | `model.lower_s` |
| Метод ломаных: поиск s* | предопределённый процесс, вторая схема | `solver.broken_lines` |
| Расчёт Q*, округление, проверка ограничений | `best_q`, `ceil(s)`, `floor(Q)`, склад и сервис | конец `solver.solve` |
| Вывод | s, Q, F, итерации, время | `cli.print_result` |

| Blok | Yang terjadi | Di kode |
|---|---|---|
| Masukan parameter | baca JSON, `--approach` | `cli.main` |
| Data benar? | tidak: tampil pesan galat dan kode 1 | `solver.validate`, `except` di `cli.main` |
| Hitung batas bawah s | `lower_s`: 118,39 atau 150 | `model.lower_s` |
| Metode garis patah: cari s* | proses terdefinisi, diagram kedua | `solver.broken_lines` |
| Hitung Q*, bulatkan, periksa batasan | `best_q`, `ceil(s)`, `floor(Q)`, gudang dan layanan | akhir `solver.solve` |
| Keluaran | s, Q, F, iterasi, waktu | `cli.print_result` |

Нижняя граница s зависит от подхода: `expected` — 100 + 1,6449 · 11,18 = 118,39; `guaranteed` — 30 · 5 = 150. Для `guaranteed` отрезок поиска [150; 200], и метод сходится за 9 итераций, а не за 175.

Batas bawah s bergantung pada pendekatan: `expected` 100 + 1,6449 × 11,18 = 118,39; `guaranteed` 30 × 5 = 150. Untuk `guaranteed` rentang pencarian [150; 200], dan metode konvergen dalam 9 iterasi, bukan 175.

### 14.2. Метод ломаных (справа) / Metode garis patah (kanan)

Обозначения слайда: **B** — лучшее найденное значение f, **R** — наименьшая из нижних оценок по всем парам соседних точек, **k** — номер итерации.

Notasi slide: **B** adalah nilai f terbaik yang ditemukan, **R** adalah yang terkecil dari batas bawah semua pasangan titik bersebelahan, **k** nomor iterasi.

Пошагово по схеме:

1. Вход: f, a, b, L, eps, max_iter. Здесь a = нижняя граница s, b = `s_max` = 200.
2. Точки (a, f(a)), (b, f(b)); k = 0.
3. Условие k < max_iter. Если нет — вывод с признаком «не сошлось».
4. B = min f. Для каждой пары соседних точек вычислить нижнюю оценку и точку x, где она минимальна. R — наименьшая из них.
5. Условие B − R ≤ eps. Если да — вывод s*, k, «сошлось».
6. Иначе вычислить f(x), вставить точку между соседями, k = k + 1, вернуться к шагу 3.

Langkah demi langkah menurut diagram:

1. Masukan: f, a, b, L, eps, max_iter. Di sini a = batas bawah s, b = `s_max` = 200.
2. Titik (a, f(a)), (b, f(b)); k = 0.
3. Kondisi k < max_iter. Jika tidak, keluaran dengan tanda «tidak konvergen».
4. B = min f. Untuk setiap pasangan titik bersebelahan hitung batas bawah dan titik x tempat batas itu minimum. R adalah yang terkecil.
5. Kondisi B − R ≤ eps. Jika ya, keluaran s*, k, «konvergen».
6. Jika tidak, hitung f(x), sisipkan titik di antara tetangganya, k = k + 1, kembali ke langkah 3.

Формулы для пары точек (x₁, f₁), (x₂, f₂) — в коде это выражение внутри `min(...)`:

Rumus untuk pasangan titik (x₁, f₁), (x₂, f₂) — di kode itu ekspresi di dalam `min(...)`:

$$R_{12}=\frac{f_1+f_2}{2}-\frac{L\,(x_2-x_1)}{2},\qquad x=\frac{x_1+x_2}{2}+\frac{f_1-f_2}{2L}$$

Первые четыре итерации на данных проекта (L = 200, eps = 0,5), пересчитаны запуском кода:

Empat iterasi pertama pada data proyek (L = 200, eps = 0,5), dihitung ulang dengan menjalankan kode:

| k | B | R | B − R | новая точка x / titik baru x | f(x) |
|---:|---:|---:|---:|---:|---:|
| 0 | 50 507,4 | 47 842,7 | 2 664,6 | 131,71 | 51 347,8 |
| 1 | 50 507,4 | 49 595,3 | 912,1 | 122,95 | 50 507,6 |
| 2 | 50 507,4 | 49 595,3 | 912,1 | 140,48 | 52 482,4 |
| 3 | 50 507,4 | 50 051,4 | 455,9 | 120,67 | 50 443,0 |

На k = 3 разница 455,9 ещё больше eps, поэтому метод продолжается. На k = 3 найдено f = 50 443,0, и B падает с 50 507 до 50 443. Остановка по B − R ≤ 0,5 наступает на итерации 175.

Pada k = 3 selisih 455,9 masih lebih besar dari eps, sehingga metode berlanjut. Pada k = 3 ditemukan f = 50.443,0, dan B turun dari 50.507 ke 50.443. Penghentian karena B − R ≤ 0,5 terjadi pada iterasi 175.

**Два выхода.** Остановка по условию даёт `converged = True` и гарантию, что ошибка не больше eps. Остановка по `max_iter` даёт `converged = False`: результат есть, но гарантии нет. Это видно в строке «Сходимость» вывода программы.

**Dua jalan keluar.** Berhenti karena kondisi memberi `converged = True` dan jaminan galat tidak lebih dari eps. Berhenti karena `max_iter` memberi `converged = False`: hasil ada, tetapi tanpa jaminan. Ini terlihat pada baris «Сходимость» di keluaran program.

### 14.3. Рисунки и таблицы к слайду 5 / Gambar dan tabel untuk slide 5

**Рисунок 3. Нижняя оценка после 5 итераций.** Серая кривая — настоящая f(s), красные точки — уже вычисленные значения, синяя ломаная — нижняя оценка по формуле из 14.2. Настоящая кривая нигде не опускается ниже ломаной; это и есть гарантия метода (при условии, что L не занижена, раздел 8).

**Gambar 3. Batas bawah setelah 5 iterasi.** Kurva abu-abu adalah f(s) sebenarnya, titik merah adalah nilai yang sudah dihitung, garis patah biru adalah batas bawah menurut rumus di 14.2. Kurva sebenarnya tidak pernah turun di bawah garis patah; itulah jaminan metode (dengan syarat L tidak terlalu kecil, bagian 8).

![Метод ломаных, 5 итераций](docs/images/slide5_broken_lines.png)

**Таблица. Как сжимается разрыв B − R.** Пересчитано запуском `plot_algoritma.py` (L = 200, eps = 0,5). Число точек равно k + 2.

**Tabel. Bagaimana selisih B − R mengecil.** Dihitung ulang dengan menjalankan `plot_algoritma.py` (L = 200, eps = 0,5). Jumlah titik sama dengan k + 2.

| k | B | R | B − R | Точек / Titik |
|---:|---:|---:|---:|---:|
| 0 | 50 507,4 | 47 842,7 | 2 664,64 | 2 |
| 5 | 50 443,0 | 50 247,2 | 195,78 | 7 |
| 10 | 50 443,0 | 50 352,4 | 90,61 | 12 |
| 25 | 50 442,8 | 50 422,0 | 20,76 | 27 |
| 50 | 50 442,8 | 50 437,3 | 5,44 | 52 |
| 100 | 50 442,8 | 50 441,4 | 1,40 | 102 |
| 150 | 50 442,8 | 50 442,1 | 0,69 | 152 |
| 175 | 50 442,8 | 50 442,3 | 0,50 | 177 |

B перестаёт меняться к 25-й итерации, а R ещё растёт: метод тратит остальные 150 итераций не на поиск минимума, а на доказательство, что лучше уже не найти. Это цена гарантии.

B berhenti berubah sekitar iterasi ke-25, sedangkan R masih naik: metode memakai 150 iterasi sisanya bukan untuk mencari minimum, tetapi untuk membuktikan bahwa tidak ada yang lebih baik. Itulah harga jaminan.

**Таблица. Символы схем ГОСТ 19.701-90, использованные на слайде.**

**Tabel. Simbol diagram GOST 19.701-90 yang dipakai di slide.**

| Символ / Simbol | Смысл / Arti | Пример на схеме / Contoh di diagram |
|---|---|---|
| Овал / Oval | начало, конец / awal, akhir | «Начало», «Конец» |
| Параллелограмм / Jajar genjang | ввод, вывод / masukan, keluaran | ввод f, a, b, L; вывод s*, k |
| Ромб / Belah ketupat | условие / kondisi | k < max_iter?; B − R ≤ eps? |
| Прямоугольник / Persegi panjang | действие / tindakan | B = min f; вставить (x, f(x)) |
| Прямоугольник с двойными линиями / Persegi panjang garis ganda | предопределённый процесс / proses terdefinisi | «Метод ломаных: поиск s*» |

---

## 15. Слайд 6 «Как методы работают вместе» подробно / Slide 6 «Cara metode bekerja bersama» secara rinci

Слайд показывает цепочку вызовов в программе: `cli.main` → `solver.validate` → `broken_lines` ⇄ `model` → `solver.solve`. Стрелка «⇄» между методом ломаных и моделью означает обмен: метод спрашивает значение, модель отвечает, и так на каждой итерации.

Slide menunjukkan rantai pemanggilan dalam program: `cli.main` → `solver.validate` → `broken_lines` ⇄ `model` → `solver.solve`. Panah «⇄» antara metode garis patah dan model berarti pertukaran: metode meminta nilai, model menjawab, begitu pada setiap iterasi.

### 15.1. Что делает каждый узел / Tugas tiap simpul

| Узел | Что получает | Что отдаёт | Что делает |
|---|---|---|---|
| `cli.main` | путь к JSON, `--approach`, `--output` | код 0 или 1 | читает файл, подменяет `approach`, печатает, сохраняет |
| `solver.validate` | словарь параметров | ничего или `ValueError` | неизвестные поля, неположительные числа, `approach`, непустой отрезок |
| `broken_lines` | `f`, a, b, L, eps, max_iter | s, число итераций, сходимость | цикл из раздела 14 |
| `model` | s и параметры | `shortage`, `best_q`, `cost`, `lower_s` | формулы из разделов 3 и 6 |
| `solver.solve` | словарь параметров | словарь результата | склеивает всё, округляет, проверяет склад и сервис |

| Simpul | Menerima | Mengembalikan | Tugas |
|---|---|---|---|
| `cli.main` | jalur JSON, `--approach`, `--output` | kode 0 atau 1 | baca berkas, timpa `approach`, cetak, simpan |
| `solver.validate` | kamus parameter | tidak ada atau `ValueError` | kolom tak dikenal, bilangan tak positif, `approach`, rentang tidak kosong |
| `broken_lines` | `f`, a, b, L, eps, max_iter | s, jumlah iterasi, konvergensi | putaran dari bagian 14 |
| `model` | s dan parameter | `shortage`, `best_q`, `cost`, `lower_s` | rumus dari bagian 3 dan 6 |
| `solver.solve` | kamus parameter | kamus hasil | menyatukan semuanya, membulatkan, memeriksa gudang dan layanan |

### 15.2. Что значит «f(s) = cost(best_q(s), s)» / Arti «f(s) = cost(best_q(s), s)»

В `solve` определена внутренняя функция `f(s)`. Она не ищет Q сама: сначала `best_q(s, c)` выбирает партию, затем `cost(Q, s, c)` считает затраты. Метод ломаных получает только `f` и отрезок и ничего не знает ни про склад, ни про спрос. Поэтому его можно проверить на простой функции без модели, как делает один из тестов.

Dalam `solve` didefinisikan fungsi dalam `f(s)`. Ia tidak mencari Q sendiri: pertama `best_q(s, c)` memilih partai, lalu `cost(Q, s, c)` menghitung biaya. Metode garis patah hanya menerima `f` dan rentang, tanpa tahu soal gudang atau permintaan. Karena itu ia bisa diuji pada fungsi sederhana tanpa model, seperti dilakukan satu uji.

Один вызов `f(s)` в цикле даёт: `shortage` → `best_q` → `cost`. За 175 итераций — 177 вызовов `f` (две концевые точки плюс по одной на итерацию), а время расчёта около 0,01 с.

Satu panggilan `f(s)` dalam putaran memberi: `shortage` → `best_q` → `cost`. Selama 175 iterasi ada 177 panggilan `f` (dua titik ujung ditambah satu per iterasi), dan waktu hitung sekitar 0,01 detik.

### 15.3. Что происходит после поиска / Yang terjadi setelah pencarian

1. `s_int = ceil(s)`: 120,53 → 121. Вверх, чтобы не нарушить сервис.
2. `q_int = floor(min(best_q(s_int), q_limit(s_int)))`: 379,5 → 379. Вниз, чтобы не нарушить склад.
3. `warehouse_ok = Q_int + s_int − d_mean·L ≤ V`: 379 + 121 − 100 = 400 ≤ 400.
4. `service_ok = s_int ≥ lower_s`: 121 ≥ 118,39.
5. Результат — словарь. `cli.print_result` печатает его, а при `--output` `json.dump` сохраняет в файл.

1. `s_int = ceil(s)`: 120,53 → 121. Ke atas, agar layanan tidak dilanggar.
2. `q_int = floor(min(best_q(s_int), q_limit(s_int)))`: 379,5 → 379. Ke bawah, agar gudang tidak dilanggar.
3. `warehouse_ok = Q_int + s_int − d_mean·L ≤ V`: 379 + 121 − 100 = 400 ≤ 400.
4. `service_ok = s_int ≥ lower_s`: 121 ≥ 118,39.
5. Hasilnya kamus. `cli.print_result` mencetaknya, dan dengan `--output` `json.dump` menyimpannya ke berkas.

### 15.4. Две проверки вне цепочки / Dua pemeriksaan di luar rantai

Перебор и Лагранж на слайде показаны отдельными карточками, потому что они не вызываются из `cli` и `solve`. Перебор запускается тестом `test_matches_brute_force`. Лагранж посчитан вручную и в коде отсутствует (раздел 9).

Pencarian menyeluruh dan Lagrange di slide ditampilkan sebagai kartu terpisah karena tidak dipanggil dari `cli` dan `solve`. Pencarian menyeluruh dijalankan oleh uji `test_matches_brute_force`. Lagrange dihitung manual dan tidak ada di kode (bagian 9).

### 15.5. Рисунки и таблицы к слайду 6 / Gambar dan tabel untuk slide 6

**Рисунок 4. Сходимость B и R.** B (лучшее значение) падает почти сразу, R (нижняя оценка) поднимается к нему снизу. Остановка, когда линии сходятся ближе чем на eps = 0,5, на итерации 175.

**Gambar 4. Konvergensi B dan R.** B (nilai terbaik) turun hampir seketika, R (batas bawah) naik ke arahnya dari bawah. Berhenti ketika kedua garis berjarak kurang dari eps = 0,5, pada iterasi 175.

![Сходимость B и R](docs/images/slide6_convergence.png)

**Таблица. Какие данные идут по цепочке на контрольном примере.** Значения получены запуском `python -m src.cli data/input.json`.

**Tabel. Data yang mengalir di sepanjang rantai pada contoh uji.** Nilai diperoleh dari menjalankan `python -m src.cli data/input.json`.

| Шаг / Langkah | Узел / Simpul | Вход / Masukan | Выход / Keluaran |
|---:|---|---|---|
| 1 | `cli.main` | `data/input.json` | словарь параметров / kamus parameter |
| 2 | `solver.validate` | словарь параметров | пусто (ошибок нет) / kosong (tanpa galat) |
| 3 | `model.lower_s` | `approach = expected` | 118,39 |
| 4 | `broken_lines` ⇄ `f(s)` | [118,39; 200], L = 200, eps = 0,5 | s = 120,53 за 175 итераций / dalam 175 iterasi |
| 5 | `model.best_q` | s = 120,53 | Q = 379,47 |
| 6 | `model.cost` | Q = 379,47, s = 120,53 | F = 50 443 |
| 7 | `solver.solve` | s, Q | s_int = 121, Q_int = 379, F_int = 50 445 |
| 8 | проверки / pemeriksaan | s_int, Q_int | склад: да, сервис: да / gudang: ya, layanan: ya |
| 9 | `cli.print_result` | словарь результата | текст в консоли, при `--output` файл JSON / teks di konsol, berkas JSON bila `--output` |

**Таблица. Сравнение двух подходов на одной цепочке.**

**Tabel. Perbandingan dua pendekatan pada rantai yang sama.**

| Показатель / Ukuran | `expected` | `guaranteed` |
|---|---:|---:|
| Нижняя граница s / Batas bawah s | 118,39 | 150 |
| Отрезок поиска / Rentang pencarian | [118,39; 200] | [150; 200] |
| s | 120,53 | 150,00 |
| Q | 379,47 | 350,00 |
| F, руб./год | 50 443 | 53 786 |
| Итераций / Iterasi | 175 | 9 |

---

## 16. Как запустить программу / Cara menjalankan program

### 16.1. Что нужно заранее / Yang disiapkan

- Python 3.10 или новее. Проверка: `python --version` (в Windows, если команда не найдена, используйте `py --version`; проект проверен на Python 3.13).
- Расчёт использует только стандартную библиотеку. Пакет `matplotlib` нужен лишь для графика.
- Все команды запускаются **из папки `app`**, а не из корня проекта. Иначе `python -m src.cli` не найдёт пакет `src`.

- Python 3.10 atau lebih baru. Periksa: `python --version` (di Windows, jika perintah tidak ditemukan, pakai `py --version`; proyek diuji di Python 3.13).
- Perhitungan hanya memakai pustaka standar. Paket `matplotlib` hanya untuk grafik.
- Semua perintah dijalankan **dari folder `app`**, bukan dari akar proyek. Jika tidak, `python -m src.cli` tidak menemukan paket `src`.

### 16.2. Шаг 1. Открыть папку / Langkah 1. Buka folder

```powershell
cd D:\ml\inventory_optimization\app
```

### 16.3. Шаг 2. Запустить на контрольном примере / Langkah 2. Jalankan pada contoh uji

Что писать:

Ketik:

```powershell
python -m src.cli data/input.json
```

Что вводить: ничего с клавиатуры не нужно, программа не задаёт вопросов. Все числа берутся из файла `data/input.json`. Единственный аргумент — путь к файлу.

Masukan: tidak perlu mengetik apa pun, program tidak mengajukan pertanyaan. Semua angka diambil dari berkas `data/input.json`. Satu-satunya argumen adalah jalur berkas.

Что должно получиться (это настоящий вывод, время расчёта у вас будет другое):

Hasil yang muncul (ini keluaran asli, waktu hitung Anda akan berbeda):

```text
Подход: expected

--- Непрерывное решение ---
Точка перезаказа s: 120.53 шт.
Размер партии Q: 379.47 шт.
Затраты F: 50443 руб./год

--- Целое решение ---
Точка перезаказа s: 121 шт.
Размер партии Q: 379 шт.
Затраты F: 50445 руб./год
Склад: выполнено
Сервис: выполнено

--- Расчёт ---
Число итераций: 175
Сходимость: да
Время расчёта: 0.0101 сек.
```

Как читать: заказывайте по 379 штук, когда запас упал до 121. Расходы около 50 445 руб./год. «Склад: выполнено» и «Сервис: выполнено» значат, что оба ограничения соблюдены. «Сходимость: да» — ошибка метода не больше eps.

Cara membaca: pesan 379 unit setiap kali stok turun ke 121. Biaya sekitar 50.445 rubel per tahun. «Склад: выполнено» dan «Сервис: выполнено» berarti kedua batasan terpenuhi. «Сходимость: да» berarti galat metode tidak lebih dari eps.

### 16.4. Шаг 3. Сменить подход / Langkah 3. Ganti pendekatan

```powershell
python -m src.cli data/input.json --approach guaranteed
```

Флаг `--approach` важнее поля в файле. Результат: s = 150, Q = 350, F = 53 786 руб./год, 9 итераций. Это дороже на 3 343 рубля, зато s рассчитано на худший случай, 30 штук в день.

Bendera `--approach` lebih diutamakan daripada kolom di berkas. Hasil: s = 150, Q = 350, F = 53.786 rubel/tahun, 9 iterasi. Lebih mahal 3.343 rubel, tetapi s dihitung untuk kasus terburuk, 30 unit per hari.

### 16.5. Шаг 4. Свои данные / Langkah 4. Data sendiri

Создайте файл, например `my.json`, в папке `app`. Достаточно указать только то, что меняется, остальное возьмётся из значений по умолчанию (таблица в `app/README.md`). Пример: хранение стоит 200 вместо 100.

Buat berkas, misalnya `my.json`, di folder `app`. Cukup tulis yang berubah, sisanya diambil dari nilai bawaan (tabel di `app/README.md`). Contoh: biaya simpan 200, bukan 100.

```json
{
  "h": 200,
  "lipschitz": 500
}
```

```powershell
python -m src.cli my.json
```

Результат: s = 118,84, Q = 335,55, F = 70 878 руб./год; целое решение 119 и 335, 335 итераций. Это совпадает со строкой h = 200 в таблице чувствительности (раздел 11).

Hasil: s = 118,84, Q = 335,55, F = 70.878 rubel/tahun; solusi bulat 119 dan 335, 335 iterasi. Ini sama dengan baris h = 200 di tabel sensitivitas (bagian 11).

**Важно.** При изменении `h` или `p` ставьте `lipschitz` не ниже 500 (раздел 8). Иначе нижняя оценка может оказаться неверной, и метод пропустит минимум.

**Penting.** Jika mengubah `h` atau `p`, setel `lipschitz` minimal 500 (bagian 8). Jika tidak, batas bawah bisa salah dan metode melewatkan minimum.

Файл должен быть в UTF-8 **без BOM**. Блокнот Windows иногда добавляет BOM, и программа выдаст `Ошибка: Unexpected UTF-8 BOM`. В этом случае сохраните файл как «UTF-8» без подписи или создайте его в редакторе кода.

Berkas harus UTF-8 **tanpa BOM**. Notepad Windows kadang menambahkan BOM, dan program akan menampilkan `Ошибка: Unexpected UTF-8 BOM`. Jika begitu, simpan sebagai «UTF-8» tanpa tanda tangan atau buat di editor kode.

### 16.6. Шаг 5. Сохранить результат / Langkah 5. Simpan hasil

```powershell
python -m src.cli data/input.json --output result.json
```

Программа печатает результат в консоль и пишет `result.json` с полями `s`, `Q`, `F`, `s_int`, `Q_int`, `F_int`, `warehouse_ok`, `service_ok`, `iterations`, `converged`, `time_sec`. Что они значат — в `app/README.md`.

Program mencetak hasil ke konsol dan menulis `result.json` berisi kolom `s`, `Q`, `F`, `s_int`, `Q_int`, `F_int`, `warehouse_ok`, `service_ok`, `iterations`, `converged`, `time_sec`. Artinya ada di `app/README.md`.

### 16.7. Параметры, которые можно менять / Parameter yang bisa diubah

| Поле | Что значит | Пример изменения |
|---|---|---|
| `d_mean` | средний спрос в день | 25 |
| `d_std` | разброс спроса | 8 |
| `d_max` | худший спрос в день (для `guaranteed`) | 35 |
| `L` | срок поставки, дни | 7 |
| `K` | стоимость одного заказа | 2000 |
| `h` | хранение штуки в год | 150 (и `lipschitz` ≥ 500) |
| `p` | потеря от недостающей штуки | 300 (и `lipschitz` ≥ 500) |
| `V` | вместимость склада | 500 |
| `s_max` | верхняя граница поиска s | 250 |
| `eps` | точность, руб./год | 0.1 |

| Kolom | Arti | Contoh perubahan |
|---|---|---|
| `d_mean` | permintaan rata-rata per hari | 25 |
| `d_std` | sebaran permintaan | 8 |
| `d_max` | permintaan terburuk per hari (untuk `guaranteed`) | 35 |
| `L` | waktu pengiriman, hari | 7 |
| `K` | biaya satu pesanan | 2000 |
| `h` | biaya simpan per unit per tahun | 150 (dan `lipschitz` ≥ 500) |
| `p` | kerugian per unit kekurangan | 300 (dan `lipschitz` ≥ 500) |
| `V` | kapasitas gudang | 500 |
| `s_max` | batas atas pencarian s | 250 |
| `eps` | ketelitian, rubel/tahun | 0.1 |

Все значения — положительные числа. Если указать неизвестное поле, ноль, минус или строку, программа остановится с ошибкой.

Semua nilai harus bilangan positif. Jika menulis kolom tak dikenal, nol, minus, atau teks, program berhenti dengan galat.

### 16.8. Какие ошибки бывают / Galat yang mungkin muncul

Проверено запуском. Код возврата во всех случаях 1.

Sudah dicoba dengan menjalankan. Kode keluar selalu 1.

| Что в файле или команде | Сообщение |
|---|---|
| `{"K": -5}` | `Ошибка: Параметр K должен быть положительным числом` |
| `{"abc": 5}` | `Ошибка: Неизвестные параметры: abc` |
| `{"V": 100}` | `Ошибка: Нет допустимых решений: проверьте s_max и V` |
| файла нет | `Ошибка: [Errno 2] No such file or directory: 'nofile.json'` |

| Isi berkas atau perintah | Pesan |
|---|---|
| `{"K": -5}` | `Ошибка: Параметр K должен быть положительным числом` |
| `{"abc": 5}` | `Ошибка: Неизвестные параметры: abc` |
| `{"V": 100}` | `Ошибка: Нет допустимых решений: проверьте s_max и V` |
| berkas tidak ada | `Ошибка: [Errno 2] No such file or directory: 'nofile.json'` |

### 16.9. Тесты и график / Uji dan grafik

Тесты (11 штук, стандартная библиотека, около 0,4 с):

Uji (11 buah, pustaka standar, sekitar 0,4 detik):

```powershell
python -m unittest discover -s tests -t . -v
```

В конце должно быть `Ran 11 tests` и `OK`.

Di akhir harus muncul `Ran 11 tests` dan `OK`.

График затрат (нужен `matplotlib`):

Grafik biaya (butuh `matplotlib`):

```powershell
python -m pip install -r requirements.txt
python -m src.plot_examples
```

Картинка сохраняется в `docs/diagrams/cost.png`.

Gambar disimpan di `docs/diagrams/cost.png`.
