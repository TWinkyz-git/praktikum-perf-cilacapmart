@echo off
cd /d D:\praktikum\cilacapmart-target\praktikum-perf
echo === Uji seluruh endpoint layanan target dengan curl ===
echo.
echo ^> curl.exe http://127.0.0.1:8080/health
curl.exe -s http://127.0.0.1:8080/health
echo.
echo.
echo ^> curl.exe http://127.0.0.1:8080/api/produk
curl.exe -s http://127.0.0.1:8080/api/produk
echo.
echo.
echo ^> curl.exe http://127.0.0.1:8080/api/produk/1
curl.exe -s http://127.0.0.1:8080/api/produk/1
echo.
echo.
echo ^> curl.exe -X POST http://127.0.0.1:8080/api/pesanan -d "{}"
curl.exe -s -X POST http://127.0.0.1:8080/api/pesanan -d "{}"
echo.
echo.
echo ^> curl.exe http://127.0.0.1:8080/api/laporan
curl.exe -s http://127.0.0.1:8080/api/laporan
echo.
echo.
echo ^> curl.exe http://127.0.0.1:8080/metrics
curl.exe -s http://127.0.0.1:8080/metrics
echo.
