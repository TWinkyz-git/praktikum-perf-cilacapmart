"""Bagian 1: halaman judul, identitas, rekap, latihan, alat & bahan, langkah kerja."""
from docx_helper import doc, h, p, code, table, figure, REPO
from docx.enum.text import WD_ALIGN_PARAGRAPH

# ---------- HALAMAN JUDUL ----------
for _ in range(3):
    doc.add_paragraph()
p("LAPORAN PRAKTIKUM", bold=True, size=20, align=WD_ALIGN_PARAGRAPH.CENTER)
p("Praktikum Pengujian Perangkat Lunak", size=14, align=WD_ALIGN_PARAGRAPH.CENTER)
p("MODUL 7", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER)
p("Performance dan Load Testing dengan Apache JMeter dan k6", bold=True, size=15,
  align=WD_ALIGN_PARAGRAPH.CENTER)
for _ in range(2):
    doc.add_paragraph()
p("Disusun oleh:", align=WD_ALIGN_PARAGRAPH.CENTER)
p("Muhammad Raihan Dwi Handika", bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER)
p("NPM: [isi NPM]", align=WD_ALIGN_PARAGRAPH.CENTER)
p("Kelas: [isi kelas]", align=WD_ALIGN_PARAGRAPH.CENTER)
p("Tanggal Praktikum: 14 Desember 2026", align=WD_ALIGN_PARAGRAPH.CENTER)
for _ in range(3):
    doc.add_paragraph()
p("PROGRAM STUDI REKAYASA KEAMANAN SIBER", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
p("JURUSAN KOMPUTER DAN BISNIS", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
p("POLITEKNIK NEGERI CILACAP", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
p("2026/2027", bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
doc.add_page_break()

# ---------- 1. IDENTITAS ----------
h("1. Identitas Praktikum", 1)
table(["Item", "Keterangan"], [
    ["NPM", "[isi NPM]"],
    ["Nama Mahasiswa", "Muhammad Raihan Dwi Handika"],
    ["Kelas", "[isi kelas]"],
    ["Tanggal Praktikum", "14 Desember 2026"],
    ["URL Proyek", REPO],
    ["Jumlah GitHub Issue", "2 (Issue #1 dan #2)"],
    ["Dosen Pengampu", "Krisna Nuresa Qodri, S.T., M.Eng."],
], widths=[2.0, 4.3])

# ---------- 2. REKAP ----------
h("2. Rekap Jenis Pengujian Kinerja", 1)
table(["Jenis", "Pola Beban yang Dijalankan", "Hasil"], [
    ["Baseline", "1 pengguna virtual, ramp-up 1 s, durasi 45 s",
     "p95 total 113,8 ms; error 0,00%; 0,99 transaksi/s. Nilai inilah yang dipakai sebagai acuan threshold."],
    ["Load", "32 pengguna virtual, ramp-up 15 s, durasi 90 s (steady state)",
     "p95 daftar 38 ms, detail 36 ms, pesanan 207,2 ms; error 0,00%; 27,88 transaksi/s. Semua sampel LULUS threshold."],
    ["Stress", "Bertahap 10, 30, 60, dan 100 pengguna; ramp-up 10 s; durasi 45 s per tahap",
     "Titik jenuh pada 60 pengguna (error 0,38%); pada 100 pengguna error 19,15% dan p95 pesanan 677 ms."],
    ["Spike", "150 pengguna, ramp-up 2 s, durasi 40 s",
     "4.316 sampel; error 44,18% (dominan HTTP 503); throughput 108,60 transaksi/s; sistem tetap hidup (graceful degradation) dan pulih penuh pada uji berikutnya."],
    ["Pemulihan (bonus)", "1 pengguna, ramp-up 1 s, durasi 30 s setelah spike",
     "p95 total 112,7 ms (baseline 113,8 ms), error 0,00% sehingga layanan pulih sepenuhnya."],
    ["Pembanding (k6)", "32 VU dan 100 VU; stages 10 s naik, 60 s tahan, 5 s turun",
     "32 VU: 26,72 req/s, p95 pesanan 187,02 ms, error 0%. 100 VU: 67,99 req/s, error 16,31%, exit code 99 (threshold dilanggar)."],
], widths=[1.1, 2.2, 3.0])

# ---------- 3. LATIHAN ----------
h("3. Jawaban Latihan 1 dan 2", 1)

h("3.1 Latihan 1 - Menghitung Beban Toko", 2)
p("Diketahui: 18.000 sesi belanja per jam, 4 permintaan per sesi, think time rata-rata 1,5 s, "
  "waktu tanggap rata-rata 0,1 s, dan kapasitas layanan pesanan 19 pesanan/detik.")
p("a. Laju kedatangan sesi (lambda):", bold=True)
p("lambda = 18.000 sesi / 3.600 detik = 5 sesi per detik.")
p("b. Durasi satu sesi (S):", bold=True)
p("S = 4 permintaan x (1,5 s think time + 0,1 s response time) = 4 x 1,6 s = 6,4 detik.")
p("c. Jumlah pengguna serentak dengan Hukum Little (N = lambda x S):", bold=True)
p("N = 5 x 6,4 = 32,0 sehingga dibulatkan ke atas menjadi 32 pengguna virtual.")
p("d. Throughput permintaan per detik:", bold=True)
p("Throughput = lambda x jumlah permintaan per sesi = 5 x 4 = 20 permintaan per detik.")
p("e. Apakah beban pesanan melampaui kapasitas?", bold=True)
p("Satu dari empat permintaan adalah pesanan, sehingga laju pesanan = 5 x 1 = 5 pesanan/detik. "
  "Kapasitas layanan pesanan 19 pesanan/detik, maka beban TIDAK melampaui kapasitas. Kapasitas "
  "terpakai = 5 / 19 x 100% = 26,3%, sehingga sisa headroom 73,7%.")

h("3.2 Latihan 2 - Merancang Skenario dan Threshold", 2)
p("a. Pola beban dan tujuan tiap jenis pengujian:", bold=True)
table(["Jenis", "Pola Beban", "Tujuan (satu kalimat)"], [
    ["Load", "Naik bertahap dari 0 ke 32 VU dalam 15 s, ditahan datar 90 s, lalu turun",
     "Memverifikasi bahwa layanan memenuhi SLO pada trafik normal/puncak hari promosi (36.000 sesi/jam)."],
    ["Stress", "Naik bertahap 10 lalu 30 lalu 60 lalu 100 VU, tiap tahap ramp-up 10 s dan tahan 45 s",
     "Menemukan titik jenuh (knee point) dan mengamati cara sistem gagal, apakah menurun bertahap atau tumbang."],
    ["Spike", "Lonjakan mendadak ke 150 VU dalam 2 s, ditahan 40 s, lalu turun",
     "Menguji ketahanan terhadap kejutan trafik dan kecepatan pemulihan setelah lonjakan."],
    ["Volume", "Beban pengguna normal (32 VU), tetapi payload dan volume baris data diperbesar",
     "Mendeteksi penurunan kinerja akibat kueri basis data tanpa indeks atau parsing data besar."],
], widths=[0.9, 2.4, 3.0])

p("b. Threshold (SLO) yang terukur beserta alasan bisnisnya:", bold=True)
table(["Metrik", "Threshold", "Alasan bisnis"], [
    ["p95 GET /api/produk", "< 150 ms",
     "Halaman katalog adalah halaman pertama yang dibuka pembeli; waktu muat di atas 150 ms membuat daftar produk terasa lambat dan pembeli cenderung keluar."],
    ["p95 GET /api/produk/{id}", "< 150 ms",
     "Halaman detail produk harus terasa instan saat pembeli membandingkan barang; tetap jauh di atas baseline (34 ms) sehingga tidak lulus tanpa syarat."],
    ["p95 POST /api/pesanan", "< 300 ms",
     "Transaksi pesanan memang lebih lambat karena menulis ke basis data, tetapi di atas 300 ms pembeli berisiko menekan tombol pesan ulang (duplikasi pesanan)."],
    ["Error rate seluruh permintaan", "< 1%",
     "Toko daring tidak boleh menolak transaksi nyata; 1% dari 36.000 sesi berarti ratusan pesanan hilang per jam promosi."],
], widths=[1.9, 1.1, 3.3])

p("c. Tiga hal yang harus disiapkan sebelum uji dijalankan agar hasil sah dan etis:", bold=True)
p("1. Threshold (SLO) ditetapkan dan ditulis sebelum pengujian, sehingga hasil tidak dinilai dengan "
  "ambang yang digeser setelah melihat angka (menghindari bias konfirmasi).")
p("2. Otorisasi tertulis dan isolasi jaringan: seluruh uji diarahkan ke 127.0.0.1 terhadap layanan "
  "simulasi milik sendiri, bukan ke domain/IP pihak ketiga (mencegah uji beban berubah menjadi DoS).")
p("3. Lingkungan uji disiapkan dan dicatat: layanan target berjalan dengan konfigurasi bawaan "
  "(POOL_PEKERJA=8, POOL_DB=2), berkas data ids.csv tersedia, JMeter dijalankan mode non-GUI, dan "
  "baseline sudah diukur sebagai pembanding.")

# ---------- 4. ALAT DAN BAHAN ----------
h("4. Alat dan Bahan", 1)
table(["Komponen", "Spesifikasi / versi"], [
    ["Perangkat keras", "Laptop Intel Core i5-13420H, RAM 15,6 GB, ruang penyimpanan di atas 15 GB"],
    ["Sistem operasi", "Windows 11 Home Single Language 10.0.26300 (64-bit)"],
    ["JDK", "Eclipse Temurin 21.0.13.1 (sesuai ketentuan JDK 17 atau lebih baru)"],
    ["Build tool", "Gradle 8.14 beserta Gradle Wrapper (gradlew.bat)"],
    ["Bahasa layanan target", "Kotlin 2.2.0 (jvmToolchain 21) dengan HttpServer bawaan JDK"],
    ["IDE", "IntelliJ IDEA 2026.2.1"],
    ["Alat uji beban 1", "Apache JMeter 5.6.3 (GUI untuk perancangan, CLI non-GUI untuk eksekusi)"],
    ["Alat uji beban 2", "Grafana k6 v2.4.0 (lokal, tanpa layanan cloud)"],
    ["Alat bantu", "curl Windows, Python 3.12 untuk rekap statistics.json dan pemantau /metrics"],
], widths=[1.9, 4.4])

# ---------- 5. LANGKAH KERJA ----------
h("5. Langkah Kerja Praktikum dan Dokumentasi", 1)

h("5.1 Membangun Layanan Target Lokal", 2)
p("Proyek dibuat dengan nama cilacapmart-target, build system Gradle, Gradle DSL Kotlin, JDK 21, "
  "group com.praktikum.testing, tanpa sample code. Berkas build.gradle.kts memuat plugin "
  "kotlin(\"jvm\") versi 2.2.0, plugin application, mainClass com.praktikum.testing.MainKt, dan "
  "jvmToolchain(21).")
p("Kelas Main.kt memakai HttpServer bawaan JDK dan membatasi konkurensi dengan dua Semaphore:")
p("1. pekerja (POOL_PEKERJA, bawaan 8): setiap endpoint /api/... wajib memperoleh 1 izin; bila tidak "
  "didapat dalam 300 ms, request langsung ditolak dengan HTTP 503.")
p("2. kolamDb (POOL_DB, bawaan 2): khusus POST /api/pesanan, mensimulasikan batas koneksi basis data.")
table(["Endpoint", "Perilaku"], [
    ["GET /health", "Cek hidup, tanpa memakai worker pool"],
    ["GET /api/produk", "Membaca katalog 5 produk, sekitar 20 ms"],
    ["GET /api/produk/{id}", "Membaca detail produk, sekitar 20 ms, 404 bila id tidak ada"],
    ["POST /api/pesanan", "Menulis pesanan, sekitar 100 ms, butuh 1 pekerja + 1 koneksi DB, balas 201"],
    ["GET /api/laporan", "Laporan berat, sekitar 300 ms"],
    ["GET /metrics", "total, ditolak, pekerjaAktif, dbAktif, poolPekerja, poolDb"],
], widths=[1.9, 4.4])
figure("intellij-project.png", "Gambar 5.1 Struktur proyek cilacapmart-target beserta Main.kt di IntelliJ IDEA")
figure("server-start.png", "Gambar 5.2 Layanan target berjalan di 127.0.0.1:8080 dengan konfigurasi bawaan Pekerja=8, Koneksi DB=2")

h("5.2 Verifikasi Endpoint dengan curl", 2)
p("Seluruh endpoint diuji manual dengan curl pada terminal kedua sebelum alat uji beban dipakai:")
code('curl.exe http://127.0.0.1:8080/health\n'
     'curl.exe http://127.0.0.1:8080/api/produk\n'
     'curl.exe http://127.0.0.1:8080/api/produk/1\n'
     'curl.exe -X POST http://127.0.0.1:8080/api/pesanan -d "{}"\n'
     'curl.exe http://127.0.0.1:8080/api/laporan\n'
     'curl.exe http://127.0.0.1:8080/metrics')
figure("curl-endpoint.png", "Gambar 5.3 Hasil pengujian seluruh endpoint dengan curl")

h("5.3 Memasang JMeter dan Menyusun Rencana Uji", 2)
p("Apache JMeter 5.6.3 diekstrak ke folder tanpa spasi (D:\\tools\\apache-jmeter-5.6.3). Rencana uji "
  "disusun dari elemen berikut: Thread Group \"User CilacapMart\" (Number of Threads "
  "${__P(pengguna,1)}, Ramp-up ${__P(rampup,1)}, Loop Count Infinite, Specify Thread lifetime dengan "
  "Duration ${__P(durasi,30)}), HTTP Request Defaults (http, 127.0.0.1, 8080), HTTP Header Manager "
  "(Content-Type: application/json), CSV Data Set Config (ids.csv, variabel id, ignore first line true, "
  "recycle true, sharing all threads), Uniform Random Timer (Constant Delay Offset 500 + Random Delay "
  "Maximum 1000 sehingga jeda 0,5 sampai 1,5 detik), tiga sampler HTTP Request, satu Response Assertion "
  "(Text Response, Contains, pola Sauce Labs Backpack), dan View Results Tree yang dinonaktifkan "
  "sebelum uji beban.")
figure("jmeter-gui-rencana.png", "Gambar 5.4 Rencana uji rencana.jmx dibuka di Apache JMeter 5.6.3 mode GUI")
p("Berkas pendukung pada folder praktikum-perf: ids.csv (kolom id berisi 1 sampai 5), rencana.jmx, "
  "perf.js, serta folder hasil/ untuk berkas .jtl dan dashboard HTML.")

h("5.4 Baseline (1 Pengguna, 45 Detik, Mode Non-GUI)", 2)
p("Jendela GUI JMeter ditutup, lalu baseline dijalankan dari CLI:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=1 -Jdurasi=45 '
     '-l hasil\\baseline.jtl -e -o hasil\\baseline')
figure("jmeter-baseline.png", "Gambar 5.5 Dashboard HTML hasil baseline 1 pengguna, 45 detik")

h("5.5 Load Test (32 Pengguna, 90 Detik)", 2)
p("Beban 32 pengguna diturunkan dari Hukum Little pada proyeksi 36.000 sesi per jam. Isi /metrics "
  "dicatat sebelum uji, lalu:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=32 -Jrampup=15 -Jdurasi=90 '
     '-l hasil\\load.jtl -e -o hasil\\load')
p("Isi /metrics sebelum uji: total 47, ditolak 0. Sesudah uji: total 2.519, ditolak 0. Selisih 2.472 "
  "permintaan sama dengan jumlah sampel JMeter, dan tidak ada satu pun permintaan yang ditolak.")
figure("jmeter-load.png", "Gambar 5.6 Dashboard HTML hasil load test 32 pengguna")

h("5.6 Stress, Spike, dan Pemulihan", 2)
p("Stress test dijalankan berurutan 10, 30, 60, dan 100 pengguna, masing-masing ramp-up 10 s dan "
  "durasi 45 s, dengan jeda 5 detik antar tahap:")
code('foreach ($p in 10, 30, 60, 100) {\n'
     '  jmeter.bat -n -t rencana.jmx "-Jpengguna=$p" "-Jrampup=10" "-Jdurasi=45" `\n'
     '    -l "hasil\\stress-$p.jtl" -e -o "hasil\\stress-$p"\n'
     '  Start-Sleep -Seconds 5\n}')
p("Isi /metrics sebelum rangkaian: total 2.519, ditolak 0. Sesudah rangkaian: total 9.166, ditolak 590 "
  "(seluruh penolakan berasal dari tahap 100 pengguna).")
figure("jmeter-stress60.png", "Gambar 5.7 Dashboard stress 60 pengguna, error mulai muncul 0,38%")
figure("jmeter-stress100.png", "Gambar 5.8 Dashboard stress 100 pengguna, error 19,15%, p95 pesanan 677 ms")
p("Spike test 150 pengguna dengan ramp-up hanya 2 detik:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=150 -Jrampup=2 -Jdurasi=40 '
     '-l hasil\\spike.jtl -e -o hasil\\spike')
p("/metrics: ditolak bertambah dari 590 menjadi 2.497, jadi 1.907 penolakan selama spike. Kode respons "
  "yang muncul adalah HTTP 503 dengan pesan server sibuk; layanan tetap hidup dan tidak crash, "
  "sehingga perilakunya termasuk penurunan kualitas yang baik (graceful degradation).")
figure("jmeter-spike.png", "Gambar 5.9 Dashboard spike 150 pengguna, error 44,18%")
p("Uji pemulihan dijalankan dengan 1 pengguna selama 30 detik tepat setelah spike.")
figure("jmeter-pulih.png", "Gambar 5.10 Dashboard uji pemulihan setelah spike, error 0,00%, p95 112,7 ms")

h("5.7 Analisis Bottleneck", 2)
p("Pemantau /metrics dijalankan setiap 3 detik sambil stress test 100 pengguna berjalan, sehingga "
  "metrik sisi klien dapat dikorelasikan dengan metrik sisi server:")
code('while ($true) { curl.exe -s http://127.0.0.1:8080/metrics; echo ""; Start-Sleep 3 }')
figure("monitor-metrics.png", "Gambar 5.11 Log pemantauan /metrics selama stress 100 pengguna")
p("Verifikasi hipotesis dilakukan dengan mengubah satu variabel saja: server dihentikan, lalu "
  "dijalankan ulang dengan POOL_DB=6 (POOL_PEKERJA tetap 8), kemudian stress 100 pengguna diulang.")
figure("jmeter-stress100db6.png", "Gambar 5.12 Stress 100 pengguna setelah POOL_DB=6, error 0,00%, p95 pesanan 144 ms")
p("Bottleneck berikutnya dicari dengan spike 150 dan 250 pengguna pada konfigurasi POOL_DB=6:")
figure("jmeter-spike250db6.png", "Gambar 5.13 Spike 250 pengguna pada POOL_DB=6, error 22,64%, worker pool jenuh")

h("5.8 Pengujian dengan k6 dan Perbandingan", 2)
p("Grafana k6 v2.4.0 dipasang di D:\\tools\\k6, lalu skenario ditulis sebagai kode pada "
  "praktikum-perf/perf.js (Performance Testing as Code): stages 10 s naik ke VU_MAKS, 60 s tahan, "
  "5 s turun; thresholds http_req_failed di bawah 1%, p95 daftar di bawah 200 ms, p95 detail di bawah "
  "200 ms, p95 pesanan di bawah 500 ms; tiga langkah VU dengan check status 200/200/201 dan think time "
  "sleep(Math.random() + 0.5).")
code('k6 run perf.js                    # 32 pengguna virtual\n'
     'k6 run -e VU_MAKS=100 perf.js     # 100 pengguna virtual\n'
     '$LASTEXITCODE                     # 0 lulus, 99 threshold dilanggar')
figure("k6-32vu.png", "Gambar 5.14 Hasil k6 run perf.js dengan 32 VU, semua threshold lulus")
figure("k6-100vu.png", "Gambar 5.15 Hasil k6 run dengan 100 VU, threshold dilanggar, exit code 99")
