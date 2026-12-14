"""Bagian 1b (revisi): langkah kerja, dengan bagian membuat proyek dilengkapi perintah
dan kotak kosong untuk screenshot IntelliJ yang ditempel sendiri."""
import os
from docx_helper import h, p, code, table, figure, slot

PROYEK = r"D:\praktikum\cilacapmart-target"


def isi_berkas(rel):
    with open(os.path.join(PROYEK, rel), encoding="utf-8") as f:
        return f.read().rstrip()


# ---------- 5. LANGKAH KERJA ----------
h("5. Langkah Kerja Praktikum dan Dokumentasi", 1)

h("5.1 Membuat Proyek dan Layanan Target (Langkah 4.2.2)", 2)
p("Bagian ini memuat seluruh perintah dan isi berkas yang dipakai untuk membangun proyek "
  "cilacapmart-target, sehingga langkahnya dapat diulang persis. Proyek dapat dibuat lewat wizard "
  "IntelliJ IDEA (sesuai modul) atau langsung dengan menuliskan berkas di bawah; keduanya menghasilkan "
  "struktur yang sama. Kotak bergaris pada bagian ini disediakan untuk menempelkan tangkapan layar "
  "IntelliJ IDEA.")

h("5.1.1 Prasyarat dan Pemeriksaan Versi", 3)
p("JDK 21 dan Gradle 8.14 sudah terpasang dan dapat dipanggil dari terminal:")
code('java -version        # openjdk version "21.0.13.1" (Eclipse Temurin)\n'
     'gradle -v           # Gradle 8.14')

h("5.1.2 Membuat Proyek lewat Wizard IntelliJ IDEA", 3)
p("Menu File > New > Project, lalu isi wizard dengan nilai berikut:")
table(["Kolom wizard", "Nilai yang diisi"], [
    ["Name", "cilacapmart-target"],
    ["Location", "D:\\praktikum"],
    ["Language", "Kotlin"],
    ["Build system", "Gradle"],
    ["Gradle DSL", "Kotlin (build.gradle.kts)"],
    ["JDK", "21 (Eclipse Temurin 21.0.13.1)"],
    ["Group", "com.praktikum.testing"],
    ["Add sample code", "TIDAK dicentang"],
    ["Advanced Settings > Gradle", "Gradle wrapper, versi 8.14"],
], widths=[2.0, 4.3])
p("Setelah menekan Create, IntelliJ IDEA membuat folder proyek beserta berkas settings.gradle.kts, "
  "build.gradle.kts, dan Gradle wrapper.")
slot("Gambar 5.1 Wizard New Project IntelliJ IDEA dengan nama cilacapmart-target, Gradle DSL Kotlin, dan JDK 21",
     "Wizard File > New > Project saat terisi seperti tabel di atas")

h("5.1.3 Menetapkan Nama Proyek dan Berkas Build", 3)
p("Berkas settings.gradle.kts di akar proyek berisi:")
code(isi_berkas("settings.gradle.kts"))
p("Berkas build.gradle.kts berisi plugin Kotlin JVM 2.2.0, plugin application, group "
  "com.praktikum.testing, mainClass com.praktikum.testing.MainKt, dan jvmToolchain(21):")
code(isi_berkas("build.gradle.kts"))
slot("Gambar 5.2 Berkas build.gradle.kts terbuka di editor IntelliJ IDEA",
     "Tab build.gradle.kts berisi plugin, group, jvmToolchain(21), dan mainClass")

h("5.1.4 Membuat Gradle Wrapper dan Memeriksa Build", 3)
p("Gradle wrapper dibuat agar proyek dapat dibangun tanpa bergantung pada Gradle global:")
code('cd D:\\praktikum\\cilacapmart-target\n'
     'gradle wrapper --gradle-version 8.14 --no-daemon\n'
     '.\\gradlew.bat build')
p("Keluaran akhir build menampilkan BUILD SUCCESSFUL.")

h("5.1.5 Membuat Package dan Kelas Main.kt", 3)
p("1. Pada panel Project, klik kanan folder src/main/kotlin, pilih New > Package, ketik "
  "com.praktikum.testing, lalu tekan Enter.")
slot("Gambar 5.3 Pembuatan package com.praktikum.testing di bawah src/main/kotlin",
     "Dialog New Package dengan nama com.praktikum.testing terisi")
p("2. Klik kanan package tersebut, pilih New > Kotlin Class/File, ketik Main, lalu tekan Enter.")
slot("Gambar 5.4 Pembuatan kelas Main.kt di dalam package com.praktikum.testing",
     "Dialog New Kotlin Class/File dengan nama Main terisi")
p("3. Isi berkas Main.kt dengan kode layanan target berikut (HttpServer bawaan JDK, dua Semaphore "
  "sebagai pembatas kapasitas, dan endpoint /health, /metrics, /api/produk, /api/pesanan, /api/laporan):")
code(isi_berkas("src/main/kotlin/com/praktikum/testing/Main.kt"))
slot("Gambar 5.5 Berkas Main.kt berisi kode layanan target di editor IntelliJ IDEA",
     "Editor IntelliJ IDEA menampilkan Main.kt lengkap dengan nomor baris")

h("5.1.6 Struktur Akhir Proyek dan Menjalankan Layanan", 3)
p("Struktur akhir proyek setelah seluruh berkas dibuat:")
code('cilacapmart-target/\n'
     '  settings.gradle.kts\n'
     '  build.gradle.kts\n'
     '  gradlew.bat\n'
     '  gradle/wrapper/\n'
     '  src/main/kotlin/com/praktikum/testing/Main.kt\n'
     '  praktikum-perf/\n'
     '    ids.csv, rencana.jmx, perf.js, rekap.py, pantau.py\n'
     '    hasil/')
figure("intellij-project.png", "Gambar 5.6 Struktur proyek cilacapmart-target dan Main.kt di panel Project IntelliJ IDEA")
p("Dua variabel lingkungan mengatur kapasitas layanan: POOL_PEKERJA (bawaan 8) dan POOL_DB (bawaan 2). "
  "Layanan dijalankan dengan:")
code('cd D:\\praktikum\\cilacapmart-target\n'
     '.\\gradlew.bat run                    # konfigurasi bawaan Pekerja=8, DB=2\n'
     '$env:POOL_DB=6 ; .\\gradlew.bat run    # contoh mengubah satu variabel kapasitas')
figure("server-start.png", "Gambar 5.7 Layanan target berjalan di 127.0.0.1:8080 dengan konfigurasi bawaan Pekerja=8, Koneksi DB=2")

h("5.1.7 Endpoint Layanan Target dan Perilakunya", 3)
table(["Endpoint", "Perilaku"], [
    ["GET /health", "Cek hidup, tanpa memakai worker pool"],
    ["GET /api/produk", "Membaca katalog 5 produk, sekitar 20 ms"],
    ["GET /api/produk/{id}", "Membaca detail produk, sekitar 20 ms, 404 bila id tidak ada"],
    ["POST /api/pesanan", "Menulis pesanan, sekitar 100 ms, butuh 1 pekerja + 1 koneksi DB, balas 201"],
    ["GET /api/laporan", "Laporan berat, sekitar 300 ms"],
    ["GET /metrics", "total, ditolak, pekerjaAktif, dbAktif, poolPekerja, poolDb"],
], widths=[1.9, 4.4])
p("Setiap endpoint /api/... wajib memperoleh 1 izin dari semaphore pekerja; bila tidak didapat dalam "
  "300 ms, request langsung ditolak dengan HTTP 503. POST /api/pesanan juga wajib memperoleh 1 izin "
  "dari semaphore kolamDb yang mensimulasikan batas koneksi basis data.")

h("5.2 Verifikasi Endpoint dengan curl", 2)
p("Seluruh endpoint diuji manual dengan curl pada terminal kedua sebelum alat uji beban dipakai:")
code('curl.exe http://127.0.0.1:8080/health\n'
     'curl.exe http://127.0.0.1:8080/api/produk\n'
     'curl.exe http://127.0.0.1:8080/api/produk/1\n'
     'curl.exe -X POST http://127.0.0.1:8080/api/pesanan -d "{}"\n'
     'curl.exe http://127.0.0.1:8080/api/laporan\n'
     'curl.exe http://127.0.0.1:8080/metrics')
figure("curl-endpoint.png", "Gambar 5.8 Hasil pengujian seluruh endpoint dengan curl")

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
figure("jmeter-gui-rencana.png", "Gambar 5.9 Rencana uji rencana.jmx dibuka di Apache JMeter 5.6.3 mode GUI")
p("Berkas pendukung pada folder praktikum-perf: ids.csv (kolom id berisi 1 sampai 5), rencana.jmx, "
  "perf.js, serta folder hasil/ untuk berkas .jtl dan dashboard HTML.")

h("5.4 Baseline (1 Pengguna, 45 Detik, Mode Non-GUI)", 2)
p("Jendela GUI JMeter ditutup, lalu baseline dijalankan dari CLI:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=1 -Jdurasi=45 '
     '-l hasil\\baseline.jtl -e -o hasil\\baseline')
figure("jmeter-baseline.png", "Gambar 5.10 Dashboard HTML hasil baseline 1 pengguna, 45 detik")

h("5.5 Load Test (32 Pengguna, 90 Detik)", 2)
p("Beban 32 pengguna diturunkan dari Hukum Little pada proyeksi 36.000 sesi per jam. Isi /metrics "
  "dicatat sebelum uji, lalu:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=32 -Jrampup=15 -Jdurasi=90 '
     '-l hasil\\load.jtl -e -o hasil\\load')
p("Isi /metrics sebelum uji: total 47, ditolak 0. Sesudah uji: total 2.519, ditolak 0. Selisih 2.472 "
  "permintaan sama dengan jumlah sampel JMeter, dan tidak ada satu pun permintaan yang ditolak.")
figure("jmeter-load.png", "Gambar 5.11 Dashboard HTML hasil load test 32 pengguna")

h("5.6 Stress, Spike, dan Pemulihan", 2)
p("Stress test dijalankan berurutan 10, 30, 60, dan 100 pengguna, masing-masing ramp-up 10 s dan "
  "durasi 45 s, dengan jeda 5 detik antar tahap:")
code('foreach ($p in 10, 30, 60, 100) {\n'
     '  jmeter.bat -n -t rencana.jmx "-Jpengguna=$p" "-Jrampup=10" "-Jdurasi=45" `\n'
     '    -l "hasil\\stress-$p.jtl" -e -o "hasil\\stress-$p"\n'
     '  Start-Sleep -Seconds 5\n}')
p("Isi /metrics sebelum rangkaian: total 2.519, ditolak 0. Sesudah rangkaian: total 9.166, ditolak 590 "
  "(seluruh penolakan berasal dari tahap 100 pengguna).")
figure("jmeter-stress60.png", "Gambar 5.12 Dashboard stress 60 pengguna, error mulai muncul 0,38%")
figure("jmeter-stress100.png", "Gambar 5.13 Dashboard stress 100 pengguna, error 19,15%, p95 pesanan 677 ms")
p("Spike test 150 pengguna dengan ramp-up hanya 2 detik:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=150 -Jrampup=2 -Jdurasi=40 '
     '-l hasil\\spike.jtl -e -o hasil\\spike')
p("/metrics: ditolak bertambah dari 590 menjadi 2.497, jadi 1.907 penolakan selama spike. Kode respons "
  "yang muncul adalah HTTP 503 dengan pesan server sibuk; layanan tetap hidup dan tidak crash, "
  "sehingga perilakunya termasuk penurunan kualitas yang baik (graceful degradation).")
figure("jmeter-spike.png", "Gambar 5.14 Dashboard spike 150 pengguna, error 44,18%")
p("Uji pemulihan dijalankan dengan 1 pengguna selama 30 detik tepat setelah spike.")
figure("jmeter-pulih.png", "Gambar 5.15 Dashboard uji pemulihan setelah spike, error 0,00%, p95 112,7 ms")

h("5.7 Analisis Bottleneck", 2)
p("Pemantau /metrics dijalankan setiap 3 detik sambil stress test 100 pengguna berjalan, sehingga "
  "metrik sisi klien dapat dikorelasikan dengan metrik sisi server:")
code('while ($true) { curl.exe -s http://127.0.0.1:8080/metrics; echo ""; Start-Sleep 3 }')
figure("monitor-metrics.png", "Gambar 5.16 Log pemantauan /metrics selama stress 100 pengguna")
p("Verifikasi hipotesis dilakukan dengan mengubah satu variabel saja: server dihentikan, lalu "
  "dijalankan ulang dengan POOL_DB=6 (POOL_PEKERJA tetap 8), kemudian stress 100 pengguna diulang.")
figure("jmeter-stress100db6.png", "Gambar 5.17 Stress 100 pengguna setelah POOL_DB=6, error 0,00%, p95 pesanan 144 ms")
p("Bottleneck berikutnya dicari dengan spike 150 dan 250 pengguna pada konfigurasi POOL_DB=6:")
figure("jmeter-spike250db6.png", "Gambar 5.18 Spike 250 pengguna pada POOL_DB=6, error 22,64%, worker pool jenuh")

h("5.8 Pengujian dengan k6 dan Perbandingan", 2)
p("Grafana k6 v2.4.0 dipasang di D:\\tools\\k6, lalu skenario ditulis sebagai kode pada "
  "praktikum-perf/perf.js (Performance Testing as Code): stages 10 s naik ke VU_MAKS, 60 s tahan, "
  "5 s turun; thresholds http_req_failed di bawah 1%, p95 daftar di bawah 200 ms, p95 detail di bawah "
  "200 ms, p95 pesanan di bawah 500 ms; tiga langkah VU dengan check status 200/200/201 dan think time "
  "sleep(Math.random() + 0.5).")
code('k6 run perf.js                    # 32 pengguna virtual\n'
     'k6 run -e VU_MAKS=100 perf.js     # 100 pengguna virtual\n'
     '$LASTEXITCODE                     # 0 lulus, 99 threshold dilanggar')
figure("k6-32vu.png", "Gambar 5.19 Hasil k6 run perf.js dengan 32 VU, semua threshold lulus")
figure("k6-100vu.png", "Gambar 5.20 Hasil k6 run dengan 100 VU, threshold dilanggar, exit code 99")
