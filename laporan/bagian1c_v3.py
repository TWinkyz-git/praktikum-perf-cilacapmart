"""Bagian 1c (v3): langkah kerja modul 4.2.5 sampai 4.2.9."""
import os
from docx_helper import h, p, code, table, figure, slot, REPO

PROYEK = r"D:\praktikum\cilacapmart-target"


def isi_berkas(rel):
    with open(os.path.join(PROYEK, rel), encoding="utf-8") as f:
        return f.read().rstrip()


# ============ 4.2.5 ============
h("5.4 Load Test (Prosedur 4.2.5)", 2)

h("A. Menentukan Beban", 3)
p("Beban diturunkan dari skenario 18.000 sampai 36.000 sesi per jam pada Latihan 1. Dengan Hukum Little "
  "(N = lambda x S): 5 sesi/detik x 6,4 detik = 32 pengguna virtual, dengan laju sekitar 20 permintaan "
  "per detik. Ramp-up dipilih 15 detik agar pengguna bertambah bertahap, dan durasi 90 detik agar "
  "tercapai kondisi steady state yang cukup panjang untuk dibaca.")

h("B. Menjalankan Load Test", 3)
p("Isi /metrics dicatat sebelum uji, lalu load test dijalankan dari CLI:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=32 -Jrampup=15 -Jdurasi=90 '
     '-l hasil\\load.jtl -e -o hasil\\load')
p("Isi /metrics sebelum uji: total 47, ditolak 0. Sesudah uji: total 2.519, ditolak 0. Selisih 2.472 "
  "permintaan sama dengan jumlah sampel JMeter, dan tidak ada satu pun permintaan yang ditolak.")
figure("jmeter-load.png", "Gambar 5.26 Dashboard HTML hasil load test 32 pengguna, 90 detik")

h("C. Menilai terhadap Threshold", 3)
table(["Sampler", "p95", "Threshold", "Hasil", "Error %", "Throughput"], [
    ["GET daftar produk", "38,0 ms", "< 150 ms", "LULUS", "0,00", "9,44/s"],
    ["GET detail produk", "36,0 ms", "< 150 ms", "LULUS", "0,00", "9,41/s"],
    ["POST pesanan", "207,2 ms", "< 300 ms", "LULUS", "0,00", "9,46/s"],
    ["Total", "170,3 ms", "error < 1%", "LULUS", "0,00", "27,88/s"],
], widths=[1.5, 0.8, 1.0, 0.9, 0.7, 0.9])
p("Seluruh threshold terpenuhi pada 32 pengguna, sehingga layanan dinyatakan siap untuk proyeksi "
  "trafik normal 36.000 sesi per jam.")

h("D. Pemeriksaan Kewajaran (Hukum Little)", 3)
p("N = 27,88 transaksi/detik x (1 s + 0,0637 s) = sekitar 29,7 pengguna, terhadap 32 pengguna yang "
  "dikonfigurasi. Selisih sekitar 7% karena angka ringkasan JMeter mencakup masa ramp-up 15 detik "
  "pertama dan sebagian pengguna virtual masih menunggu think time ketika durasi uji habis.")

# ============ 4.2.6 ============
h("5.5 Stress Test, Spike Test, dan Pemulihan (Prosedur 4.2.6)", 2)

h("A. Stress Test Bertahap", 3)
p("Stress test dijalankan berurutan 10, 30, 60, dan 100 pengguna, masing-masing ramp-up 10 detik dan "
  "durasi 45 detik, dengan jeda 5 detik antar tahap agar sistem sempat kembali tenang:")
code('foreach ($p in 10, 30, 60, 100) {\n'
     '  jmeter.bat -n -t rencana.jmx "-Jpengguna=$p" "-Jrampup=10" "-Jdurasi=45" `\n'
     '    -l "hasil\\stress-$p.jtl" -e -o "hasil\\stress-$p"\n'
     '  Start-Sleep -Seconds 5\n}')
p("Isi /metrics sebelum rangkaian: total 2.519, ditolak 0. Sesudah rangkaian: total 9.166, ditolak 590 "
  "(seluruh penolakan berasal dari tahap 100 pengguna).")
figure("jmeter-stress60.png", "Gambar 5.27 Dashboard stress 60 pengguna, error mulai muncul 0,38%")
figure("jmeter-stress100.png", "Gambar 5.28 Dashboard stress 100 pengguna, error 19,15%, p95 pesanan 677 ms")

h("B. Rekap Hasil Stress", 3)
table(["Pengguna", "Throughput Total", "p95 daftar", "p95 detail", "p95 pesanan", "Error %"], [
    ["10", "8,17 tps", "43,8 ms", "43,9 ms", "124,0 ms", "0,00"],
    ["30", "25,20 tps", "43,0 ms", "41,0 ms", "225,0 ms", "0,00"],
    ["60", "48,22 tps", "66,2 ms", "79,5 ms", "408,4 ms", "0,38"],
    ["100", "68,39 tps", "326,0 ms", "327,0 ms", "677,0 ms", "19,15"],
], widths=[1.0, 1.2, 1.0, 1.0, 1.1, 0.8])

h("C. Menemukan Titik Jenuh", 3)
p("Titik jenuh berada pada 60 pengguna, karena error baru muncul (0,38%) tepat setelah throughput "
  "melewati sekitar 48 transaksi/detik, sedangkan pada 10 dan 30 pengguna masih bersih. Sampler yang "
  "pertama memburuk adalah POST /api/pesanan: p95 bergerak 124, 225, 408, lalu 677 ms. Kedua sampler "
  "baca ikut memburuk pada 100 pengguna (p95 sekitar 326 ms, error 18,71% dan 14,40%) padahal tidak "
  "memakai basis data, sehingga keterlambatannya merupakan akibat, bukan sebab.")

h("D. Spike Test", 3)
p("Spike test 150 pengguna dengan ramp-up hanya 2 detik, lalu diukur reaksi layanan:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=150 -Jrampup=2 -Jdurasi=40 '
     '-l hasil\\spike.jtl -e -o hasil\\spike')
p("/metrics: ditolak bertambah dari 590 menjadi 2.497, sehingga 1.907 penolakan terjadi selama spike. "
  "Kode respons yang muncul adalah HTTP 503 dengan pesan server sibuk; layanan tetap hidup dan tidak "
  "crash, sehingga perilakunya termasuk penurunan kualitas yang baik (graceful degradation).")
figure("jmeter-spike.png", "Gambar 5.29 Dashboard spike 150 pengguna, error 44,18%")

h("E. Pemulihan", 3)
p("Uji pemulihan dijalankan dengan 1 pengguna selama 30 detik tepat setelah spike, untuk melihat apakah "
  "layanan kembali ke kondisi baseline:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=1 -Jrampup=1 -Jdurasi=30 '
     '-l hasil\\pulih.jtl -e -o hasil\\pulih')
p("Hasil: p95 total 112,7 ms, error 0,00%, throughput 0,91 transaksi/detik. Angka ini hampir sama "
  "dengan baseline (p95 113,8 ms), sehingga layanan pulih sepenuhnya dan semaphore terbukti tidak "
  "bocor karena blok finally selalu mengembalikan izin.")
figure("jmeter-pulih.png", "Gambar 5.30 Dashboard uji pemulihan setelah spike, error 0,00%, p95 112,7 ms")

# ============ 4.2.7 ============
h("5.6 Analisis Bottleneck (Prosedur 4.2.7)", 2)

h("A. Langkah 1 dan 2: Titik Jenuh dan Endpoint Terdampak", 3)
p("Data yang dipakai adalah kolom Error % dan 95th pct per sampler pada laporan HTML hasil\\stress-30, "
  "hasil\\stress-60, dan hasil\\stress-100. Titik jenuh 60 pengguna; endpoint yang paling parah adalah "
  "POST /api/pesanan (p95 677 ms, error 24,52% pada 100 pengguna).")

h("B. Langkah 3: Korelasi dengan Metrik Sisi Server (/metrics)", 3)
p("Pemantau /metrics dijalankan setiap 3 detik pada terminal kedua sambil stress test 100 pengguna "
  "berjalan, sehingga metrik sisi klien dapat dikorelasikan dengan metrik sisi server:")
code('while ($true) { curl.exe -s http://127.0.0.1:8080/metrics; echo ""; Start-Sleep 3 }')
figure("monitor-metrics.png", "Gambar 5.31 Log pemantauan /metrics selama stress 100 pengguna")
table(["Metrik", "Nilai puncak saat uji", "Ukuran pool", "Status"], [
    ["pekerjaAktif", "8", "poolPekerja = 8", "PENUH"],
    ["dbAktif", "2", "poolDb = 2", "PENUH"],
], widths=[1.4, 1.6, 1.6, 1.0])
p("Kedua sumber daya penuh. Koneksi basis data jenuh lebih dulu dan menjadi penyebab utama penolakan "
  "503, sedangkan worker pool juga jenuh karena thread tertahan menunggu koneksi basis data tersebut.")

h("C. Langkah 4: Hipotesis dari Kapasitas Teoretis", 3)
p("Dari laporan stress-100: sampel POST /api/pesanan 963 dengan error 22,74%.")
p("Kapasitas DB teoretis = poolDb / waktu proses = 2 / 0,1 s = 20 pesanan/detik.")
p("Pesanan berhasil aktual = 963 x (1 - 0,2274) / 45 s = sekitar 16,5 pesanan/detik.")
p("Hipotesis: penyempitan utama ada pada kolam koneksi basis data (poolDb = 2), karena setiap POST "
  "memegang satu koneksi sekitar 100 ms dan permintaan yang menunggu lebih dari 300 ms langsung "
  "ditolak. Hasil aktual 16,5 pesanan/detik mendekati angka teoretis 20 pesanan/detik (sekitar 83%), "
  "sehingga hipotesis terbukti kuat.")

h("D. Langkah 5: Verifikasi dengan Mengubah Satu Variabel", 3)
p("Server dihentikan, lalu dijalankan ulang dengan hanya POOL_DB diubah dari 2 menjadi 6; POOL_PEKERJA "
  "tetap 8 dan beban tetap 100 pengguna:")
code('$env:POOL_DB=6 ; .\\gradlew.bat run\n'
     'jmeter.bat -n -t rencana.jmx -Jpengguna=100 -Jrampup=10 -Jdurasi=45 '
     '-l hasil\\stress-100-db6.jtl -e -o hasil\\stress-100-db6')
table(["Metrik", "Sebelum (POOL_DB=2)", "Sesudah (POOL_DB=6)"], [
    ["p95 POST /api/pesanan", "672,0 ms", "144,0 ms"],
    ["Error % POST /api/pesanan", "22,74%", "0,00%"],
    ["Throughput total", "66,65 tps", "84,10 tps"],
    ["dbAktif maksimum (/metrics)", "2 (antre)", "6 (maksimum pool, tidak lagi antre)"],
], widths=[2.2, 2.1, 2.2])
figure("jmeter-stress100db6.png", "Gambar 5.32 Stress 100 pengguna setelah POOL_DB=6, error 0,00%, p95 pesanan 144 ms")

h("E. Mencari Penyempitan Berikutnya", 3)
p("Dengan server tetap POOL_DB=6, beban dinaikkan lagi untuk mencari batas berikutnya:")
code('jmeter.bat -n -t rencana.jmx -Jpengguna=150 -Jrampup=2 -Jdurasi=40 '
     '-l hasil\\spike-150-db6.jtl -e -o hasil\\spike-150-db6\n'
     'jmeter.bat -n -t rencana.jmx -Jpengguna=250 -Jrampup=2 -Jdurasi=40 '
     '-l hasil\\spike-250-db6.jtl -e -o hasil\\spike-250-db6')
p("Spike 150 pengguna menghasilkan error 0,35% (hampir bersih), sedangkan spike 250 pengguna "
  "menghasilkan error 22,64% dengan p95 pesanan 424 ms. /metrics saat spike 250 menunjukkan "
  "pekerjaAktif mentok di 8 (= poolPekerja) dan dbAktif mentok di 6, sehingga penyempitan berpindah "
  "dari koneksi basis data ke worker thread.")
figure("jmeter-spike250db6.png", "Gambar 5.33 Spike 250 pengguna pada POOL_DB=6, error 22,64%, worker pool jenuh")

# ============ 4.2.8 ============
h("5.7 Pengujian dengan k6 dan Perbandingan (Prosedur 4.2.8)", 2)

h("A. Menginstal k6", 3)
p("1. Unduh k6 untuk Windows dari laman rilis resmi (arsip zip, karena pemasangan melalui berkas MSI "
  "memerlukan hak administrator).")
p("2. Ekstrak ke folder tanpa spasi, pada praktikum ini D:\\tools\\k6.")
p("3. Periksa pemasangan dari terminal:")
code('D:\\tools\\k6\\k6.exe version    # k6 v2.4.0')
slot("Gambar 5.34 k6 v2.4.0 terpasang dan dapat dipanggil dari terminal",
     "Keluaran perintah k6 version di terminal")

h("B. Menulis Skenario", 3)
p("Skenario ditulis sebagai kode pada praktikum-perf/perf.js (Performance Testing as Code): stages 10 "
  "detik naik ke VU_MAKS, 60 detik tahan, 5 detik turun; thresholds http_req_failed di bawah 1%, p95 "
  "daftar di bawah 200 ms, p95 detail di bawah 200 ms, p95 pesanan di bawah 500 ms; tiga langkah VU "
  "dengan check status 200/200/201 dan think time sleep(Math.random() + 0.5).")
code(isi_berkas("praktikum-perf/perf.js"))
slot("Gambar 5.35 Berkas perf.js berisi skenario k6 di editor",
     "Berkas perf.js terbuka dengan blok options, thresholds, dan tiga langkah http request")

h("C. Menjalankan Pengujian dan Membaca Hasil", 3)
code('cd D:\\praktikum\\cilacapmart-target\\praktikum-perf\n'
     'D:\\tools\\k6\\k6.exe run perf.js                  # 32 pengguna virtual\n'
     'D:\\tools\\k6\\k6.exe run -e VU_MAKS=100 perf.js   # 100 pengguna virtual\n'
     '$LASTEXITCODE                                     # 0 lulus, 99 threshold dilanggar')
figure("k6-32vu.png", "Gambar 5.36 Hasil k6 run perf.js dengan 32 VU, semua threshold lulus")
figure("k6-100vu.png", "Gambar 5.37 Hasil k6 run dengan 100 VU, threshold dilanggar, exit code 99")
table(["Metrik", "JMeter (32 VU)", "k6 (32 VU)"], [
    ["Throughput", "27,88 transaksi/s", "26,72 request/s"],
    ["p95 daftar", "38,0 ms", "30,41 ms"],
    ["p95 detail", "36,0 ms", "30,46 ms"],
    ["p95 pesanan", "207,2 ms", "187,02 ms"],
    ["Error %", "0,00%", "0,00%"],
    ["Iterasi / siklus", "814 POST pesanan", "695 iterasi penuh (3 request per iterasi)"],
], widths=[1.6, 2.2, 2.5])
p("Selisih angka disebabkan tiga hal: (1) durasi dan pola ramp-up berbeda (JMeter 15 detik naik lalu "
  "90 detik tahan; k6 10 detik naik, 60 detik tahan, 5 detik turun); (2) generator jeda berbeda "
  "(JMeter Uniform Random Timer dijalankan sebelum tiap sampler, k6 sleep dijalankan sesudah request); "
  "(3) metode perhitungan persentil dan overhead runtime berbeda (JVM dibanding Go).")

# ============ 4.2.9 ============
h("5.8 Laporan dan Konsolidasi ke GitHub Issues (Prosedur 4.2.9)", 2)
p("Proyek dijadikan repositori Git, lalu didorong ke GitHub agar temuan dapat dilacak sebagai Issue:")
code('git init\n'
     'git add .\n'
     'git commit -m "Layanan target dan skrip uji beban CilacapMart"\n'
     'gh repo create praktikum-perf-cilacapmart --public --source=. --remote=origin --push\n'
     'gh issue create --title "[Bottleneck] poolDb=2 menolak 22,74% POST /api/pesanan pada beban 100 pengguna" --label bug\n'
     'gh issue create --title "[Bottleneck] Worker pool (poolPekerja=8) jenuh pada spike 250 pengguna setelah POOL_DB=6" --label bug')
p("Repositori hasil: " + REPO)
slot("Gambar 5.38 Halaman repositori praktikum-perf-cilacapmart di GitHub",
     "Halaman utama repositori GitHub, memperlihatkan struktur folder dan dua Issue terbuka")
