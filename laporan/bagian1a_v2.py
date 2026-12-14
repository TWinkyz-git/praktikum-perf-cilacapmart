"""Bagian 1a (revisi): halaman judul, identitas, rekap, latihan, alat dan bahan."""
from docx_helper import doc, h, p, table, REPO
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
