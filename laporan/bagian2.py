"""Bagian 2: lembar kerja hasil, analisis bottleneck, laporan uji, GitHub, lampiran."""
from docx_helper import h, p, code, table, figure, REPO

# ---------- 6. LEMBAR KERJA ----------
h("6. Lembar Kerja Hasil Praktikum", 1)

h("6.1 Baseline dan Threshold (4.3.4)", 2)
table(["Sampler", "Sampel", "Error %", "Rata-rata", "Median", "p90", "p95", "p99", "Throughput"], [
    ["GET daftar produk", "15", "0,00", "31,1 ms", "30 ms", "42,4 ms", "46,0 ms", "46,0 ms", "0,35/s"],
    ["GET detail produk", "14", "0,00", "29,6 ms", "30 ms", "33,5 ms", "34,0 ms", "34,0 ms", "0,34/s"],
    ["POST pesanan", "14", "0,00", "112,1 ms", "112 ms", "120,5 ms", "127,0 ms", "127,0 ms", "0,34/s"],
    ["Total", "43", "0,00", "56,9 ms", "33 ms", "112,6 ms", "113,8 ms", "127,0 ms", "0,99/s"],
], widths=[1.3, 0.6, 0.6, 0.8, 0.6, 0.6, 0.6, 0.6, 0.8])
table(["Metrik", "Threshold", "Alasan"], [
    ["p95 GET daftar produk", "< 150 ms",
     "Halaman katalog pertama yang dilihat pembeli; baseline 46 ms sehingga threshold memberi ruang "
     "sekitar 3 kali lipat tetapi tetap menolak sistem yang melambat drastis."],
    ["p95 GET detail produk", "< 150 ms",
     "Perbandingan produk harus terasa instan; baseline 34 ms."],
    ["p95 POST pesanan", "< 300 ms",
     "Operasi tulis memang lebih berat (baseline 127 ms); di atas 300 ms pembeli berisiko menekan "
     "tombol pesan ulang."],
    ["Error rate seluruh permintaan", "< 1 persen",
     "1% dari 36.000 sesi per jam berarti ratusan transaksi hilang pada hari promosi."],
], widths=[1.7, 1.2, 3.4])
p("Pemeriksaan Hukum Little (1 pengguna): perkiraan 1 / (1 s think time + 0,056 s response time) = "
  "0,95 permintaan/detik; terukur 0,99 transaksi/detik. Selisih di bawah 5%, jadi rencana uji wajar.")

h("6.2 Hasil Load Test 32 Pengguna (4.3.5)", 2)
table(["Sampler", "p95", "Threshold", "Lulus / Gagal", "Error %", "Throughput"], [
    ["GET daftar produk", "38,0 ms", "< 150 ms", "LULUS", "0,00", "9,44/s"],
    ["GET detail produk", "36,0 ms", "< 150 ms", "LULUS", "0,00", "9,41/s"],
    ["POST pesanan", "207,2 ms", "< 300 ms", "LULUS", "0,00", "9,46/s"],
    ["Total", "170,3 ms", "error < 1%", "LULUS", "0,00", "27,88/s"],
], widths=[1.5, 0.8, 1.0, 1.1, 0.7, 0.9])
p("Isi /metrics sebelum uji: total 47, ditolak 0. Sesudah uji: total 2.519, ditolak 0. Jadi permintaan "
  "yang ditolak selama load test adalah 0.")
p("Pemeriksaan Hukum Little: N = 27,88 transaksi/s x (1 s + 0,0637 s) = sekitar 29,7 pengguna, terhadap "
  "32 pengguna yang dikonfigurasi. Selisih sekitar 7% karena angka ringkasan JMeter mencakup masa "
  "ramp-up 15 detik pertama (pengguna belum penuh) dan sebagian VU masih menunggu think time ketika "
  "durasi uji habis.")

h("6.3 Hasil Stress, Spike, dan Pemulihan (4.3.6)", 2)
table(["Pengguna", "Throughput Total", "p95 daftar", "p95 detail", "p95 pesanan", "Error %"], [
    ["10", "8,17 tps", "43,8 ms", "43,9 ms", "124,0 ms", "0,00"],
    ["30", "25,20 tps", "43,0 ms", "41,0 ms", "225,0 ms", "0,00"],
    ["60", "48,22 tps", "66,2 ms", "79,5 ms", "408,4 ms", "0,38"],
    ["100", "68,39 tps", "326,0 ms", "327,0 ms", "677,0 ms", "19,15"],
    ["Spike 150", "108,60 tps", "329,0 ms", "329,0 ms", "689,0 ms", "44,18"],
    ["Pemulihan (1)", "0,91 tps", "58,0 ms", "33,0 ms", "113,0 ms", "0,00"],
], widths=[1.0, 1.2, 1.0, 1.0, 1.1, 0.8])
p("Titik jenuh menurut data adalah 60 pengguna, karena error mulai muncul 0,38% tepat setelah "
  "throughput melewati sekitar 48 transaksi/detik. Sampler pertama yang memburuk adalah POST "
  "/api/pesanan: p95 melonjak dari 225 ms pada 30 pengguna menjadi 408 ms pada 60 pengguna, lalu "
  "677 ms pada 100 pengguna, dengan error 24,52% yang paling parah di antara ketiga sampler.")
p("Pola pada kedua sampler baca: keduanya ikut memburuk, yaitu p95 naik dari sekitar 43 ms menjadi "
  "326 ms dan error naik ke 18,71% untuk daftar produk serta 14,40% untuk detail produk ketika POST "
  "pesanan melambat. Kedua endpoint itu tidak menyentuh basis data, sehingga keterlambatannya bukan "
  "sebab melainkan akibat: worker thread habis tertahan menunggu koneksi basis data yang penuh "
  "(cascading bottleneck).")

h("6.4 Perbandingan JMeter dan k6 (32 Pengguna, 4.3.7)", 2)
table(["Metrik", "JMeter", "k6"], [
    ["Throughput", "27,88 transaksi/s", "26,72 request/s"],
    ["p95 daftar", "38,0 ms", "30,41 ms"],
    ["p95 detail", "36,0 ms", "30,46 ms"],
    ["p95 pesanan", "207,2 ms", "187,02 ms"],
    ["Error %", "0,00%", "0,00%"],
    ["Iterasi / siklus", "814 POST pesanan", "695 iterasi penuh (3 request per iterasi)"],
], widths=[1.6, 2.2, 2.5])
p("Kelebihan dan kekurangan dari pengalaman langsung:", bold=True)
p("JMeter: kelebihan berupa perancangan visual yang mudah dipahami, laporan HTML kaya (statistik per "
  "sampler, grafik Active Threads Over Time, Response Times Over Time), dan dukungan puluhan protokol. "
  "Kekurangan berupa konsumsi memori JVM yang besar, mode GUI dilarang saat eksekusi beban, serta "
  "rencana uji tersimpan sebagai XML yang sulit di-review di Git.")
p("k6: kelebihan berupa footprint memori sangat kecil, skenario berupa kode JavaScript sehingga mudah "
  "di-versioning dan masuk pipeline CI/CD, dan threshold otomatis menggagalkan pipeline lewat exit code "
  "99. Kekurangan berupa laporan bawaan hanya teks terminal (butuh output tambahan untuk grafik) dan "
  "perancangan skenario menuntut kemampuan menulis kode.")
p("Penyebab angka tidak persis sama:", bold=True)
p("1. Perbedaan durasi dan pola ramp-up. JMeter naik 15 detik lalu tahan 90 detik (total 105 detik), "
  "sedangkan k6 naik 10 detik, tahan 60 detik, lalu turun 5 detik (total 75 detik). Angka ringkasan "
  "JMeter memuat masa ramp-up lebih panjang, sehingga p95-nya cenderung lebih tinggi.")
p("2. Perbedaan generator jeda acak. JMeter memakai Uniform Random Timer (offset 500 ms ditambah random "
  "0 sampai 1000 ms) yang dijalankan sebelum setiap sampler, sedangkan k6 memakai "
  "sleep(Math.random() + 0.5) yang dijalankan sesudah request. Akibatnya distribusi think time dan "
  "jumlah iterasi berbeda.")
p("3. Perbedaan metode perhitungan persentil dan overhead runtime. JMeter (JVM) menghitung persentil "
  "dari seluruh sampel .jtl, k6 (Go) memakai histogram dengan resolusi berbeda, dan overhead runtime "
  "JVM lebih besar daripada runtime Go. Selisih p95 sekitar 3 sampai 20 ms pada beban ini masih wajar.")

# ---------- 7. ANALISIS BOTTLENECK ----------
h("7. Analisis Bottleneck (Metode Enam Langkah)", 1)

h("7.1 Langkah 1 dan 2: Titik Jenuh dan Endpoint Terdampak", 2)
p("Data yang dipakai: laporan HTML hasil\\stress-30, hasil\\stress-60, dan hasil\\stress-100 pada kolom "
  "Error % dan 95th pct per sampler.")
p("1. Titik jenuh terjadi pada 60 pengguna karena error mulai muncul di atas 0% (0,38%), setelah pada "
  "10 dan 30 pengguna masih bersih 0,00%. Pada 100 pengguna error meledak menjadi 19,15%.")
p("2. Sampler yang pertama kali dan paling parah memburuk adalah POST /api/pesanan: p95 bergerak "
  "124 menjadi 225 menjadi 408 menjadi 677 ms, dengan error 0% menjadi 0% menjadi 1,16% menjadi "
  "24,52%.")
p("3. Kedua sampler baca (GET /api/produk dan GET /api/produk/{id}) ikut naik dari p95 sekitar 43 ms "
  "menjadi sekitar 326 ms dengan error 18,71% dan 14,40% saat POST pesanan melambat. Keduanya tidak "
  "membutuhkan basis data, sehingga keterlambatannya adalah akibat dari worker thread yang habis "
  "tertahan menunggu koneksi DB.")

h("7.2 Langkah 3: Korelasi dengan Metrik Sisi Server (/metrics)", 2)
p("Pemantauan memakai tiga terminal: terminal 1 menjalankan server target dengan konfigurasi bawaan, "
  "terminal 2 mencetak /metrics setiap 3 detik, dan terminal 3 menjalankan JMeter stress 100 pengguna.")
table(["Metrik", "Nilai puncak saat uji", "Ukuran pool", "Status"], [
    ["pekerjaAktif", "8", "poolPekerja = 8", "PENUH"],
    ["dbAktif", "2", "poolDb = 2", "PENUH"],
], widths=[1.4, 1.6, 1.6, 1.0])
p("Sumber daya yang penuh: keduanya. Koneksi basis data (dbAktif = 2) jenuh lebih dulu dan menjadi "
  "penyebab utama penolakan 503, sedangkan worker pool (pekerjaAktif = 8) juga jenuh karena thread "
  "tertahan menunggu koneksi DB tersebut.")

h("7.3 Langkah 4: Hipotesis dari Kapasitas Teoretis", 2)
p("Dari laporan stress-100: jumlah sampel POST /api/pesanan adalah 963 dan error 22,74% (desimal "
  "0,2274).")
p("Kapasitas DB secara teoretis = poolDb / waktu proses = 2 / 0,1 s = 20 pesanan per detik.")
p("Pesanan berhasil per detik (aktual) = 963 x (1 - 0,2274) / 45 s = sekitar 16,5 pesanan per detik.")
p("Hipotesis: penyempitan utama berada pada kolam koneksi basis data (poolDb = 2) karena setiap POST "
  "/api/pesanan memegang satu koneksi selama sekitar 100 ms, sehingga koneksi hanya sanggup melayani "
  "sekitar 20 pesanan/detik; ketika laju pesanan melebihi angka itu, request menunggu lebih dari 300 ms "
  "lalu ditolak dengan HTTP 503.")
p("Hasil aktual 16,5 pesanan/detik mendekati angka teoretis 20 pesanan/detik (sekitar 83%). Selisih "
  "wajar karena adanya jitter acak 0 sampai 9 ms dan batas tunggu semaphore 300 ms. Karena kedua angka "
  "berdekatan, hipotesis terbukti kuat.")

h("7.4 Langkah 5: Verifikasi dengan Mengubah Satu Variabel", 2)
p("Server dihentikan, lalu dijalankan ulang dengan hanya POOL_DB yang diubah dari 2 menjadi 6; "
  "POOL_PEKERJA tetap 8 dan beban tetap 100 pengguna.")
table(["Metrik", "Sebelum (POOL_DB=2)", "Sesudah (POOL_DB=6)"], [
    ["p95 POST /api/pesanan", "672,0 ms", "144,0 ms"],
    ["Error % POST /api/pesanan", "22,74%", "0,00%"],
    ["Throughput total", "66,65 transaksi/s", "84,10 transaksi/s"],
    ["dbAktif maksimum (/metrics)", "2", "6 (maksimum pool, tidak lagi antre)"],
], widths=[2.2, 2.0, 2.1])
p("Bottleneck berikutnya, dengan server tetap POOL_DB=6: spike 150 pengguna menghasilkan error 0,35%, "
  "sedangkan spike 250 pengguna menghasilkan error 22,64% dengan p95 pesanan 424 ms.")
p("Masih ada penolakan: ya, pada spike 250 pengguna sebesar 22,64% berupa HTTP 503; pada spike 150 "
  "pengguna hampir bersih (0,35%).")
p("Sumber daya yang kini penuh menurut /metrics adalah worker pool: pekerjaAktif mentok di 8 yang sama "
  "dengan poolPekerja, sekaligus dbAktif mentok di 6. Artinya penyempitan berpindah dari basis data ke "
  "worker thread.")

h("7.5 Langkah 6: Rekomendasi Perbaikan Berbasis Data", 2)
p("1. Sesuaikan rasio POOL_DB dan POOL_PEKERJA secara seimbang (prioritas utama).", bold=True)
p("Bukti: menaikkan POOL_DB dari 2 menjadi 6 pada satu variabel menurunkan p95 pesanan dari 672 ms ke "
  "144 ms, menurunkan error dari 22,74% ke 0%, dan menaikkan throughput dari 66,65 ke 84,10 tps. Dengan "
  "poolDb=6 dan waktu proses 0,1 s, kapasitas teoretis menjadi 60 pesanan/detik, jauh di atas laju "
  "pesanan pada trafik normal sekitar 9,5 pesanan/detik.")
p("2. Terapkan Bulkhead Pattern, yaitu memisahkan worker pool operasi baca dan tulis (prioritas tinggi).",
  bold=True)
p("Bukti: pada stress 100 pengguna dengan POOL_DB=2, endpoint baca yang tidak menyentuh DB ikut gagal "
  "dengan error 18,71% dan 14,40% hanya karena worker tertahan menunggu koneksi DB. Pemisahan pool "
  "mencegah satu komponen lambat menjatuhkan layanan lain.")
p("3. Terapkan caching pada endpoint katalog GET /api/produk (prioritas sedang).", bold=True)
p("Bukti: data katalog bersifat statis (5 produk, sekitar 20 ms per request) dan menyumbang 2 dari 3 "
  "permintaan per siklus pengguna. Dengan cache, kedua endpoint baca hampir tidak memakai worker "
  "sehingga headroom worker pool untuk spike 250 pengguna bertambah.")
p("4. Tambahkan antrean asinkron untuk operasi tulis (prioritas sedang).", bold=True)
p("Bukti: pola penolakan selalu dimulai dari POST /api/pesanan, yaitu p95 408 ms pada 60 pengguna dan "
  "677 ms pada 100 pengguna, sehingga operasi tulis adalah titik paling rapuh saat lonjakan.")
p("Verifikasi kesesuaian dengan kode Main.kt:", bold=True)
p("1. Status hipotesis: TERBUKTI. Fungsi denganPekerja memakai pekerja.tryAcquire(300 ms), dan konteks "
  "/api/pesanan memakai kolamDb.tryAcquire(300 ms). Bila salah satunya gagal, request langsung ditolak "
  "503 lewat fungsi tolak() atau lewat nilai null. Mekanisme itulah yang terlihat pada data: penolakan "
  "muncul ketika dbAktif sama dengan poolDb (2) dan pekerjaAktif sama dengan poolPekerja (8).")
p("2. Pembelajaran dari kode: pertama, bottleneck pada sistem nyata sering berasal dari batas sumber "
  "daya yang dipilih dengan sengaja (ukuran pool), bukan dari kode yang salah. Kedua, jitter acak 0 "
  "sampai 9 ms dan batas tunggu 300 ms menjelaskan mengapa p95 melompat ke angka sekitar 300 ms dan "
  "sekitar 600 ms, yaitu dua kali tunggu berurutan (pekerja lalu koneksi DB). Ketiga, blok finally yang "
  "selalu melepas semaphore mencegah kebocoran izin, sehingga setelah beban turun layanan langsung "
  "pulih; hal ini terbukti pada uji pemulihan dengan p95 112,7 ms dan error 0%.")

# ---------- 8. LAPORAN UJI KINERJA ----------
h("8. Laporan Uji Kinerja", 1)

h("8.1 Ringkasan Eksekutif", 2)
p("Layanan CilacapMart pada konfigurasi bawaan (Pekerja=8, Koneksi DB=2) hanya mampu melayani sekitar "
  "48 transaksi/detik secara bersih, titik jenuhnya tercapai pada 60 pengguna virtual, dan pada 100 "
  "pengguna 19,15% permintaan ditolak. Bottleneck utamanya adalah kolam koneksi basis data (poolDb=2) "
  "dengan kapasitas teoretis 20 pesanan/detik dan terukur 16,5 pesanan/detik. Menaikkan POOL_DB menjadi "
  "6 saja sudah menghapus seluruh kegagalan pada 100 pengguna, yaitu error 0% dan p95 pesanan turun "
  "dari 672 ms ke 144 ms. Rekomendasi utama: seimbangkan rasio POOL_DB/POOL_PEKERJA, pisahkan worker "
  "pool baca dan tulis, lalu tambahkan caching katalog.")

h("8.2 Tujuan dan Threshold", 2)
p("Tujuan: memverifikasi kesiapan API toko daring menghadapi proyeksi 36.000 sesi per jam, setara "
  "sekitar 32 pengguna serentak dan 20 sampai 30 permintaan per detik, sekaligus menemukan batas "
  "kapasitasnya.")
table(["Metrik", "SLO", "Alasan"], [
    ["p95 GET daftar produk", "< 150 ms", "Halaman katalog adalah kesan pertama pembeli"],
    ["p95 GET detail produk", "< 150 ms", "Perbandingan produk harus terasa instan"],
    ["p95 POST pesanan", "< 300 ms", "Mencegah pembeli menekan pesan ulang (duplikasi transaksi)"],
    ["Error rate total", "< 1%", "1% dari 36.000 sesi berarti ratusan transaksi hilang per jam"],
], widths=[1.9, 1.0, 3.4])

h("8.3 Lingkungan dan Beban", 2)
p("Spesifikasi: Intel Core i5-13420H, RAM 15,6 GB, Windows 11 versi 10.0.26300, JDK 21 Temurin, "
  "Apache JMeter 5.6.3 mode CLI, Grafana k6 v2.4.0 lokal. Layanan target dan generator uji berjalan "
  "pada komputer yang sama, sehingga hasilnya cenderung lebih konservatif dibanding lingkungan terpisah.")
table(["Parameter", "Nilai"], [
    ["Model pengguna", "1 VU = 3 permintaan per siklus (GET daftar, GET detail, POST pesanan)"],
    ["Think time", "Uniform Random 0,5 sampai 1,5 detik sebelum tiap permintaan"],
    ["Data masukan", "ids.csv (id 1 sampai 5), recycle on EOF, sharing all threads"],
    ["Beban load test", "32 VU, ramp-up 15 s, tahan 90 s"],
    ["Beban stress", "10 / 30 / 60 / 100 VU, ramp-up 10 s, tahan 45 s"],
    ["Beban spike", "150 VU, ramp-up 2 s, tahan 40 s"],
    ["Pemulihan", "1 VU, 30 s, dijalankan sesudah spike"],
], widths=[1.6, 4.7])

h("8.4 Hasil", 2)
table(["Skenario", "Throughput", "p95 pesanan", "Error %", "Kesimpulan"], [
    ["Baseline (1 VU)", "0,99 tps", "127,0 ms", "0,00", "Acuan, jauh di bawah SLO"],
    ["Load (32 VU)", "27,88 tps", "207,2 ms", "0,00", "LULUS semua SLO"],
    ["Stress 60 VU", "48,22 tps", "408,4 ms", "0,38", "p95 pesanan GAGAL (ambang 300 ms)"],
    ["Stress 100 VU", "68,39 tps", "677,0 ms", "19,15", "GAGAL berat, titik jenuh terlampaui"],
    ["Spike 150 VU", "108,60 tps", "689,0 ms", "44,18", "GAGAL, 503 dominan, sistem tetap hidup"],
    ["Pemulihan (1 VU)", "0,91 tps", "113,0 ms", "0,00", "Pulih penuh (p95 mendekati baseline 113,8 ms)"],
    ["Stress 100 VU (POOL_DB=6)", "84,10 tps", "144,0 ms", "0,00", "LULUS setelah perbaikan"],
    ["Spike 250 VU (POOL_DB=6)", "187,47 tps", "424,0 ms", "22,64", "GAGAL, worker pool jenuh"],
], widths=[1.7, 0.9, 1.0, 0.7, 2.0])

h("8.5 Temuan Bottleneck", 2)
p("Hipotesis: kolam koneksi basis data (poolDb=2) adalah penyempitan utama, karena setiap POST "
  "/api/pesanan memegang satu koneksi selama sekitar 100 ms sehingga kapasitasnya sekitar 20 "
  "pesanan/detik.")
p("Bukti: (1) /metrics menunjukkan dbAktif mentok di 2 dan pekerjaAktif mentok di 8 selama stress 100 "
  "pengguna; (2) POST /api/pesanan selalu memburuk lebih dulu dibanding kedua endpoint baca; (3) laju "
  "pesanan berhasil 16,5 per detik mendekati kapasitas teoretis 20 per detik.")
p("Hasil verifikasi: mengubah satu variabel (POOL_DB dari 2 ke 6) menurunkan p95 pesanan dari 672 ke "
  "144 ms, error dari 22,74% ke 0%, dan menaikkan throughput dari 66,65 ke 84,10 tps. Hipotesis "
  "terbukti. Penyempitan berikutnya adalah worker pool (poolPekerja=8), terlihat pada spike 250 "
  "pengguna dengan error 22,64% dan pekerjaAktif mentok di 8.")

h("8.6 Rekomendasi (berurutan prioritas)", 2)
p("1. Seimbangkan POOL_DB dan POOL_PEKERJA, misalnya POOL_DB 6 sampai 8 dengan POOL_PEKERJA 16. Bukti: "
  "error 22,74% menjadi 0% pada beban 100 pengguna.")
p("2. Terapkan Bulkhead Pattern berupa pool worker terpisah untuk baca dan tulis. Bukti: endpoint baca "
  "ikut gagal 14,40% sampai 18,71% padahal tidak memakai DB.")
p("3. Tambahkan caching pada katalog statis GET /api/produk. Bukti: 2 dari 3 permintaan per siklus "
  "adalah operasi baca.")
p("4. Tambahkan antrean asinkron untuk penulisan pesanan. Bukti: kegagalan selalu dimulai dari POST "
  "/api/pesanan.")

h("8.7 Keterbatasan", 2)
p("1. Layanan target dan generator beban (JMeter/k6) berjalan pada komputer yang sama, sehingga CPU dan "
  "RAM saling berebut; kapasitas sebenarnya di lingkungan terpisah kemungkinan lebih tinggi.")
p("2. Angka ringkasan JMeter mencakup masa ramp-up (15 detik pada load test), sehingga nilainya sedikit "
  "lebih berat daripada kondisi steady state murni.")
p("3. Durasi uji pendek (40 sampai 90 detik) sehingga belum dapat menyimpulkan adanya kebocoran "
  "memori atau thread; untuk itu perlu soak test 8 sampai 24 jam yang di luar lingkup modul.")
p("4. Pengujian hanya pada 127.0.0.1 tanpa jaringan nyata, sehingga latensi jaringan dan packet loss "
  "tidak terukur.")

# ---------- 9. GITHUB ----------
h("9. Konsolidasi Temuan ke GitHub", 1)
p("Repositori proyek: " + REPO)
p("Dua Issue dibuat dengan struktur baku Bug Report:")
table(["Issue", "Judul", "Severity", "Priority"], [
    ["#1", "[Bottleneck] poolDb=2 menolak 22,74% POST /api/pesanan pada beban 100 pengguna", "High", "P1"],
    ["#2", "[Bottleneck] Worker pool (poolPekerja=8) jenuh pada spike 250 pengguna setelah POOL_DB=6", "Medium", "P2"],
], widths=[0.6, 4.1, 0.8, 0.8])
p("Setiap Issue memuat lingkungan, langkah reproduksi berupa perintah uji, hasil yang diharapkan "
  "(threshold), hasil aktual berupa angka, bukti berupa dashboard dan /metrics, severity dan priority, "
  "serta rekomendasi perbaikan.")
figure("github-issue-1.png", "Gambar 9.1 GitHub Issue #1, temuan bottleneck kolam koneksi basis data")

# ---------- 10. LAMPIRAN ----------
h("10. Lampiran: Perintah yang Dipakai", 1)
p("Seluruh perintah dijalankan dari folder D:\\praktikum\\cilacapmart-target\\praktikum-perf.")
code('# Layanan target dengan konfigurasi bawaan\n'
     'cd D:\\praktikum\\cilacapmart-target && .\\gradlew.bat run\n\n'
     '# Layanan target dengan satu variabel diubah\n'
     '$env:POOL_DB=6 ; .\\gradlew.bat run\n\n'
     '# Baseline 1 pengguna, 45 detik\n'
     'java -jar D:\\tools\\apache-jmeter-5.6.3\\bin\\ApacheJMeter.jar -n -t rencana.jmx `\n'
     '  "-Jpengguna=1" "-Jdurasi=45" -l "hasil\\baseline.jtl" -e -o "hasil\\baseline"\n\n'
     '# Load test 32 pengguna, 90 detik\n'
     'java -jar D:\\tools\\apache-jmeter-5.6.3\\bin\\ApacheJMeter.jar -n -t rencana.jmx `\n'
     '  "-Jpengguna=32" "-Jrampup=15" "-Jdurasi=90" -l "hasil\\load.jtl" -e -o "hasil\\load"\n\n'
     '# Stress bertahap 10, 30, 60, 100\n'
     'foreach ($p in 10, 30, 60, 100) {\n'
     '  java -jar D:\\tools\\apache-jmeter-5.6.3\\bin\\ApacheJMeter.jar -n -t rencana.jmx `\n'
     '    "-Jpengguna=$p" "-Jrampup=10" "-Jdurasi=45" `\n'
     '    -l "hasil\\stress-$p.jtl" -e -o "hasil\\stress-$p"\n'
     '  Start-Sleep -Seconds 5\n'
     '}\n\n'
     '# Spike 150 pengguna dan uji pemulihan 1 pengguna\n'
     'java -jar D:\\tools\\apache-jmeter-5.6.3\\bin\\ApacheJMeter.jar -n -t rencana.jmx `\n'
     '  "-Jpengguna=150" "-Jrampup=2" "-Jdurasi=40" -l "hasil\\spike.jtl" -e -o "hasil\\spike"\n'
     'java -jar D:\\tools\\apache-jmeter-5.6.3\\bin\\ApacheJMeter.jar -n -t rencana.jmx `\n'
     '  "-Jpengguna=1" "-Jrampup=1" "-Jdurasi=30" -l "hasil\\pulih.jtl" -e -o "hasil\\pulih"\n\n'
     '# Pemantau /metrics setiap 3 detik\n'
     'while ($true) { curl.exe -s http://127.0.0.1:8080/metrics; echo ""; Start-Sleep 3 }\n\n'
     '# k6\n'
     'k6 run perf.js\n'
     'k6 run -e VU_MAKS=100 perf.js\n'
     '$LASTEXITCODE   # 0 lulus, 99 threshold dilanggar')

# ---------- 11. CATATAN ----------
h("11. Catatan Sebelum Submit (deviasi kecil dari modul)", 1)
p("1. JDK yang terpasang adalah Temurin 21.0.13.1 dan jvmToolchain(21) dipakai apa adanya. Modul "
  "menyebut JDK 17 atau lebih baru, jadi pemakaian JDK 21 tetap sesuai ketentuan.")
p("2. Apache JMeter, k6, dan Gradle dipasang di D:\\tools (folder tanpa spasi). Perintah pada modul yang "
  "menuliskan path C:\\Software\\Install Dir\\... disesuaikan dengan lokasi ini.")
p("3. Rencana uji memuat elemen yang sama seperti modul (Thread Group, HTTP Request Defaults, HTTP "
  "Header Manager, CSV Data Set Config, Uniform Random Timer, tiga sampler, Response Assertion, dan View "
  "Results Tree nonaktif), tetapi berkas rencana.jmx ditulis sebagai XML dan dibuka di GUI JMeter untuk "
  "diperiksa (Gambar 5.22), bukan diklik satu per satu dari menu.")
p("4. Kiwi TCMS tidak dipakai karena prosedur 4.2 tidak memuat satu pun langkah yang memerlukannya; "
  "pencatatan test case, rencana, dan hasil dilakukan langsung di repositori GitHub.")
p("5. Angka hasil berbeda dari contoh pada modul (misalnya modul menyebut error 1,85% pada 60 pengguna, "
  "sedangkan hasil praktik ini 0,38%) karena data yang dilaporkan adalah hasil eksekusi nyata pada mesin "
  "ini, bukan angka contoh.")
p("6. NPM dan Kelas masih berupa placeholder [isi NPM] dan [isi kelas], mohon diisi sebelum submit.")
