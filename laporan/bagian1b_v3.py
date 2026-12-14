"""Bagian 1b (v3): langkah kerja modul 4.2.2 sampai 4.2.4, dengan kotak kosong untuk screenshot."""
import os
from docx_helper import h, p, code, table, figure, slot

PROYEK = r"D:\praktikum\cilacapmart-target"


def isi_berkas(rel):
    with open(os.path.join(PROYEK, rel), encoding="utf-8") as f:
        return f.read().rstrip()


h("5. Langkah Kerja Praktikum dan Dokumentasi", 1)
p("Bagian ini mengikuti urutan prosedur modul 4.2.2 sampai 4.2.9. Setiap langkah memuat perintah atau "
  "isi berkas yang benar-benar dipakai pada praktikum ini. Kotak bergaris bertuliskan TEMPEL "
  "SCREENSHOT DI SINI adalah tempat menempelkan tangkapan layar IntelliJ IDEA maupun JMeter yang belum "
  "tersedia saat laporan ini disusun.")

# ============ 4.2.2 ============
h("5.1 Membangun Layanan Target Lokal (Prosedur 4.2.2)", 2)
p("Layanan dibangun dari server HTTP bawaan JDK sehingga tidak memerlukan library tambahan. Alasan "
  "memakai layanan buatan sendiri dan bukan situs latihan publik adalah uji beban tidak boleh "
  "diarahkan ke sistem milik pihak lain, dan kapasitas layanan ini diketahui sehingga bottleneck dapat "
  "diverifikasi.")

h("A. Membuat Proyek", 3)
p("1. Di IntelliJ IDEA pilih File > New > Project, isi wizard seperti tabel berikut, lalu klik Create.")
table(["Kolom wizard", "Nilai yang diisi"], [
    ["Name", "cilacapmart-target"],
    ["Location", "D:\\praktikum"],
    ["Language", "Kotlin"],
    ["Build system", "Gradle"],
    ["Gradle DSL", "Kotlin (build.gradle.kts)"],
    ["JDK", "21 (Eclipse Temurin 21.0.13.1, memenuhi ketentuan JDK 17 atau lebih baru)"],
    ["Group", "id.ac.pnc.target"],
    ["Add sample code", "TIDAK dicentang"],
    ["Advanced Settings > Gradle", "Gradle wrapper 8.14"],
], widths=[2.0, 4.3])
slot("Gambar 5.1 Wizard New Project IntelliJ IDEA: nama cilacapmart-target, Build system Gradle, Gradle DSL Kotlin, JDK 21",
     "Wizard File > New > Project saat terisi sesuai tabel di atas, sebelum menekan Create")

p("2. Buka build.gradle.kts. Pertahankan baris kotlin(\"jvm\") version \"...\" dan blok "
  "kotlin { jvmToolchain(...) } dari template.")
slot("Gambar 5.2 Berkas build.gradle.kts hasil template wizard terbuka di editor IntelliJ IDEA",
     "Tab build.gradle.kts tepat setelah proyek dibuat")

p("3. Tambahkan plugin application dan pengaturan kelas utama sehingga berkas build.gradle.kts berisi "
  "kode berikut, lalu klik Sync Gradle Changes pada notifikasi kanan atas. Kolom Group pada wizard "
  "memakai id.ac.pnc.target sesuai langkah modul, sedangkan kelompok group di berkas ini mengikuti kode "
  "modul yaitu com.praktikum.testing.")
code(isi_berkas("build.gradle.kts"))
p("Berkas settings.gradle.kts pada akar proyek berisi:")
code(isi_berkas("settings.gradle.kts"))
slot("Gambar 5.3 Klik Sync Gradle Changes setelah plugin application dan mainClass ditambahkan",
     "Notifikasi Gradle di kanan atas editor, atau panel Gradle yang selesai melakukan sync")

p("4. Tambahkan package com.praktikum.testing pada folder src/main/kotlin: klik kanan "
  "src/main/kotlin > New > Package, ketik com.praktikum.testing, lalu tekan Enter.")
slot("Gambar 5.4 Pembuatan package com.praktikum.testing di bawah src/main/kotlin",
     "Dialog New Package dengan nama com.praktikum.testing terisi, sebelum menekan Enter")

p("5. Tambahkan class dengan nama Main.kt pada package com.praktikum.testing: klik kanan package > "
  "New > Kotlin Class/File, ketik Main, lalu tekan Enter.")
slot("Gambar 5.5 Pembuatan berkas Main.kt di dalam package com.praktikum.testing",
     "Dialog New Kotlin Class/File dengan nama Main terisi, sebelum menekan Enter")

h("B. Membuat Layanan untuk Pengujian", 3)
p("1. Buka Main.kt dan tambahkan kode berikut. Kelas ini memakai HttpServer bawaan JDK, membatasi "
  "konkurensi dengan dua Semaphore (pekerja dan kolamDb), serta mencatat metrik internal secara "
  "thread-safe memakai AtomicLong dan AtomicInteger.")
code(isi_berkas("src/main/kotlin/com/praktikum/testing/Main.kt"))
slot("Gambar 5.6 Berkas Main.kt berisi kode layanan target di editor IntelliJ IDEA",
     "Editor IntelliJ IDEA menampilkan Main.kt lengkap dengan nomor baris dan penanda package")

p("Wrapper Gradle dibuat agar proyek dapat dibangun tanpa bergantung pada Gradle global, lalu build "
  "diperiksa dari terminal proyek:")
code('cd D:\\praktikum\\cilacapmart-target\n'
     'gradle wrapper --gradle-version 8.14 --no-daemon\n'
     '.\\gradlew.bat build        # keluaran akhir BUILD SUCCESSFUL')

h("C. Memahami Rancangan", 3)
p("Rancangan sengaja memuat dua batas kapasitas yang dapat diubah lewat variabel lingkungan, sehingga "
  "bottleneck dapat diverifikasi dengan mengubah satu variabel saja:")
table(["Endpoint", "Perilaku"], [
    ["GET /health", "Cek hidup, tanpa memakai worker pool"],
    ["GET /api/produk", "Membaca katalog 5 produk, sekitar 20 ms, butuh 1 izin pekerja"],
    ["GET /api/produk/{id}", "Membaca detail produk, sekitar 20 ms, 404 bila id tidak ada"],
    ["POST /api/pesanan", "Menulis pesanan, sekitar 100 ms, butuh 1 izin pekerja + 1 izin kolamDb, balas 201"],
    ["GET /api/laporan", "Laporan berat, sekitar 300 ms (Tugas 2)"],
    ["GET /metrics", "total, ditolak, pekerjaAktif, dbAktif, poolPekerja, poolDb"],
], widths=[1.9, 4.4])
p("Setiap endpoint /api/... wajib memperoleh 1 izin dari semaphore pekerja dengan batas tunggu 300 ms; "
  "bila gagal, request langsung ditolak dengan HTTP 503. Variabel POOL_PEKERJA (bawaan 8) mengatur "
  "jumlah worker dan POOL_DB (bawaan 2) mengatur jumlah koneksi basis data.")

h("D. Menjalankan dan Memverifikasi Layanan Target", 3)
p("1. Layanan dijalankan dari terminal proyek. Struktur akhir proyek terlihat pada panel Project "
  "IntelliJ IDEA.")
figure("intellij-project.png", "Gambar 5.7 Struktur akhir proyek cilacapmart-target dan Main.kt di panel Project IntelliJ IDEA")
code('cd D:\\praktikum\\cilacapmart-target\n'
     '.\\gradlew.bat run                    # konfigurasi bawaan Pekerja=8, Koneksi DB=2\n'
     '$env:POOL_DB=6 ; .\\gradlew.bat run    # contoh mengubah satu variabel kapasitas')
figure("server-start.png", "Gambar 5.8 Layanan target berjalan di 127.0.0.1:8080 dengan konfigurasi bawaan Pekerja=8, Koneksi DB=2")
p("2. Buka terminal kedua dan verifikasi setiap endpoint dengan curl:")
code('curl.exe http://127.0.0.1:8080/health\n'
     'curl.exe http://127.0.0.1:8080/api/produk\n'
     'curl.exe http://127.0.0.1:8080/api/produk/1\n'
     'curl.exe -X POST http://127.0.0.1:8080/api/pesanan -d "{}"\n'
     'curl.exe http://127.0.0.1:8080/api/laporan\n'
     'curl.exe http://127.0.0.1:8080/metrics')
figure("curl-endpoint.png", "Gambar 5.9 Hasil pengujian seluruh endpoint dengan curl (status 200, 201, dan 404 sesuai rancangan)")

# ============ 4.2.3 ============
h("5.2 Memasang JMeter dan Menyusun Rencana Uji (Prosedur 4.2.3)", 2)

h("A. Menginstal JMeter", 3)
p("1. Buka laman https://jmeter.apache.org/download_jmeter.cgi")
p("2. Unduh arsip biner Apache JMeter berupa berkas .zip (bukan arsip sumber).")
p("3. Ekstrak ke folder tanpa spasi pada namanya, pada praktikum ini D:\\tools\\apache-jmeter-5.6.3.")
p("4. Buka folder bin dan jalankan jmeter.bat (Windows) atau jmeter.sh (macOS/Linux).")
slot("Gambar 5.10 Apache JMeter 5.6.3 terbuka dalam mode GUI dengan Test Plan kosong",
     "Jendela utama JMeter setelah menjalankan bin\\jmeter.bat")

h("B. Menyiapkan Berkas Data", 3)
p("1. Buat folder praktikum-perf pada proyek: klik kanan akar proyek > New > Directory.")
p("2. Pada folder praktikum-perf, buat ids.csv berisi:")
code(isi_berkas("praktikum-perf/ids.csv"))
slot("Gambar 5.11 Berkas ids.csv di dalam folder praktikum-perf",
     "Berkas ids.csv terbuka di editor IntelliJ IDEA atau terlihat pada panel Project")

h("C. Menyusun Rencana Uji melalui Antarmuka Grafis", 3)
p("Rencana uji disusun dengan klik kanan pada elemen induk, memilih Add, lalu memilih jenis elemen.")

p("1. Thread Group. Klik kanan Test Plan > Add > Threads (Users) > Thread Group. Beri nama "
  "\"User CilacapMart\" dan isi: Number of Threads (users) ${__P(pengguna,1)}, Ramp-up period "
  "${__P(rampup,1)}, Loop Count centang Infinite, centang Specify Thread lifetime, lalu Duration "
  "${__P(durasi,30)}. Ekspresi ${__P(nama,nilaiAwal)} membaca properti dari baris perintah dan memakai "
  "nilai awal bila tidak diberikan.")
slot("Gambar 5.12 Thread Group \"User CilacapMart\" dengan Number of Threads ${__P(pengguna,1)}",
     "Panel Thread Group di JMeter dengan kolom sesuai langkah di atas")

p("2. HTTP Request Defaults. Klik kanan Thread Group > Add > Config Element > HTTP Request Defaults. "
  "Isi Protocol http, Server Name or IP 127.0.0.1, Port Number 8080.")
slot("Gambar 5.13 HTTP Request Defaults dengan Protocol http, Server 127.0.0.1, Port 8080",
     "Panel HTTP Request Defaults yang sudah terisi")

p("3. HTTP Header Manager. Klik kanan Thread Group > Add > Config Element > HTTP Header Manager. "
  "Tambahkan baris Name: Content-Type, Value: application/json.")
slot("Gambar 5.14 HTTP Header Manager dengan baris Content-Type: application/json",
     "Panel HTTP Header Manager yang berisi satu baris header")

p("4. CSV Data Set Config. Klik kanan Thread Group > Add > Config Element > CSV Data Set Config. Isi "
  "Filename ids.csv, Variable Names id, Ignore first line True, Delimiter \",\", Recycle on EOF True, "
  "Stop thread on EOF False, Sharing mode All threads.")
slot("Gambar 5.15 CSV Data Set Config dengan Filename ids.csv dan Variable Names id",
     "Panel CSV Data Set Config yang sudah terisi lengkap")

p("5. Sampler pertama: klik kanan Thread Group > Add > Sampler > HTTP Request, namai GET daftar produk, "
  "Method GET, Path /api/produk.")
slot("Gambar 5.16 Sampler HTTP Request GET daftar produk dengan Path /api/produk",
     "Panel sampler GET daftar produk")

p("6. Sampler kedua: HTTP Request bernama GET detail produk, Method GET, Path /api/produk/${id}.")
slot("Gambar 5.17 Sampler HTTP Request GET detail produk dengan Path /api/produk/${id}",
     "Panel sampler GET detail produk")

p("7. Sampler ketiga: HTTP Request bernama POST pesanan, Method POST, Path /api/pesanan, dan pada tab "
  "Body Data isi {\"produkId\":${id},\"jumlah\":1}.")
slot("Gambar 5.18 Sampler HTTP Request POST pesanan dengan Body Data {\"produkId\":${id},\"jumlah\":1}",
     "Panel sampler POST pesanan pada tab Body Data")

p("8. Timer (think time): klik kanan Thread Group > Add > Timer > Uniform Random Timer. Isi Random "
  "Delay Maximum 1000 dan Constant Delay Offset 500, sehingga jeda acak antara 0,5 dan 1,5 detik "
  "sebelum tiap permintaan.")
slot("Gambar 5.19 Uniform Random Timer dengan Random Delay Maximum 1000 dan Constant Delay Offset 500",
     "Panel Uniform Random Timer")

p("9. Assertion: klik kanan sampler GET daftar produk > Add > Assertions > Response Assertion. Field to "
  "Test pilih Text Response, Pattern Matching Rules pilih Contains, klik Add lalu tambahkan pola "
  "\"Sauce Labs Backpack\". Assertion ini memastikan isi respons benar, bukan sekadar berstatus 200.")
slot("Gambar 5.20 Response Assertion dengan pola \"Sauce Labs Backpack\"",
     "Panel Response Assertion pada sampler GET daftar produk")

p("10. Listener untuk debug: klik kanan Thread Group > Add > Listener > View Results Tree.")
slot("Gambar 5.21 View Results Tree sebagai listener untuk pemeriksaan awal",
     "Panel View Results Tree yang baru ditambahkan")

p("Pohon rencana uji setelah seluruh elemen ditambahkan:")
figure("jmeter-gui-rencana.png", "Gambar 5.22 Pohon rencana uji rencana.jmx di Apache JMeter 5.6.3 mode GUI")

h("D. Mencoba dengan Satu Pengguna", 3)
p("1. Pastikan layanan target masih berjalan.")
p("2. Simpan rencana uji sebagai rencana.jmx pada folder praktikum-perf (File > Save Test Plan as).")
p("3. Klik tombol Start (panah hijau). Dengan nilai awal, uji berjalan 1 pengguna selama 30 detik.")
slot("Gambar 5.23 Hasil percobaan pertama: seluruh sampler hijau di View Results Tree",
     "View Results Tree menunjukkan GET daftar produk 200, GET detail produk 200, POST pesanan 201 beserta isi Response data")
slot("Gambar 5.24 View Results Tree dinonaktifkan (klik kanan > Disable) sebelum uji beban",
     "Pohon rencana dengan View Results Tree berwarna abu-abu atau nonaktif")
p("4. Periksa bahwa GET daftar produk berstatus 200 dan POST pesanan berstatus 201; klik satu sampler "
  "untuk melihat isi Response data. Bila ada yang merah, baca pesan kesalahannya dan perbaiki "
  "(penyebab umum: layanan target tidak berjalan atau salah port).")
p("5. Setelah semuanya hijau, hapus atau nonaktifkan View Results Tree dan simpan kembali rencana uji. "
  "Listener ini dilarang aktif pada uji beban karena menyimpan seluruh data respons di memori.")

# ============ 4.2.4 ============
h("5.3 Baseline dan Penetapan Threshold (Prosedur 4.2.4)", 2)

h("A. Menjalankan Baseline dalam Mode Non-GUI", 3)
p("1. Tutup jendela GUI JMeter agar tidak memakai sumber daya.")
p("2. Buka terminal pada folder praktikum-perf, lalu buat folder hasil: mkdir hasil.")
p("3. Jalankan baseline dari CLI:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=1 -Jdurasi=45 '
     '-l hasil\\baseline.jtl -e -o hasil\\baseline')
p("Pilihan -n menjalankan mode non-GUI, -e -o menghasilkan dashboard HTML, dan -l menulis berkas .jtl.")
figure("jmeter-baseline.png", "Gambar 5.25 Dashboard HTML hasil baseline 1 pengguna, 45 detik")

h("B. Membaca Dashboard", 3)
p("Dashboard dibuka dari hasil\\baseline\\index.html. Yang dibaca adalah tabel Statistics per sampler "
  "(Samples, Average, Median, 90th pct, 95th pct, 99th pct, Error %, Throughput) serta bagian Errors.")
table(["Sampler", "Sampel", "Error %", "Rata-rata", "Median", "p90", "p95", "p99", "Throughput"], [
    ["GET daftar produk", "15", "0,00", "31,1 ms", "30 ms", "42,4 ms", "46,0 ms", "46,0 ms", "0,35/s"],
    ["GET detail produk", "14", "0,00", "29,6 ms", "30 ms", "33,5 ms", "34,0 ms", "34,0 ms", "0,34/s"],
    ["POST pesanan", "14", "0,00", "112,1 ms", "112 ms", "120,5 ms", "127,0 ms", "127,0 ms", "0,34/s"],
    ["Total", "43", "0,00", "56,9 ms", "33 ms", "112,6 ms", "113,8 ms", "127,0 ms", "0,99/s"],
], widths=[1.3, 0.6, 0.6, 0.8, 0.6, 0.6, 0.6, 0.6, 0.8])

h("C. Menetapkan Threshold (SLO)", 3)
p("Threshold ditetapkan sebelum uji beban dijalankan, berdasarkan baseline dan alasan bisnis:")
table(["Metrik", "Threshold", "Alasan"], [
    ["p95 GET daftar produk", "< 150 ms",
     "Halaman katalog adalah kesan pertama pembeli; baseline 46 ms sehingga threshold masih memberi ruang sekitar 3 kali lipat."],
    ["p95 GET detail produk", "< 150 ms", "Perbandingan produk harus terasa instan; baseline 34 ms."],
    ["p95 POST pesanan", "< 300 ms",
     "Operasi tulis lebih berat (baseline 127 ms); di atas 300 ms pembeli berisiko menekan tombol pesan ulang."],
    ["Error rate seluruh permintaan", "< 1%",
     "1% dari 36.000 sesi per jam berarti ratusan transaksi hilang pada hari promosi."],
], widths=[1.7, 1.1, 3.5])

h("D. Memeriksa Kewajaran dengan Hukum Little", 3)
p("Perkiraan throughput untuk 1 pengguna = 1 / (1 s think time + 0,056 s response time) = 0,95 "
  "permintaan/detik, sedangkan hasil terukur 0,99 transaksi/detik. Selisih di bawah 5%, sehingga "
  "rencana uji wajar dan tidak menghasilkan beban yang tidak masuk akal.")
