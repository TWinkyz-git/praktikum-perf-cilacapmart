@echo off
cd /d D:\praktikum\cilacapmart-target\praktikum-perf
echo === k6 run perf.js (32 pengguna virtual) ===
D:\tools\k6\k6.exe run perf.js 2>&1
echo.
echo EXITCODE=%ERRORLEVEL%
