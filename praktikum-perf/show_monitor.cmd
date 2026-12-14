@echo off
cd /d D:\praktikum\cilacapmart-target\praktikum-perf
echo === Pemantauan /metrics selama stress test 100 pengguna (setiap 3 detik) ===
echo Format: jam  {total, ditolak, pekerjaAktif, dbAktif, poolPekerja, poolDb}
echo.
type hasil\monitor-stress-100-pantau.log
