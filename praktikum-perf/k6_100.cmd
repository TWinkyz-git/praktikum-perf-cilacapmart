@echo off
cd /d D:\praktikum\cilacapmart-target\praktikum-perf
echo === k6 run -e VU_MAKS=100 perf.js (melampaui titik jenuh) ===
D:\tools\k6\k6.exe run -e VU_MAKS=100 perf.js 2>&1
echo.
echo EXITCODE=%ERRORLEVEL%
