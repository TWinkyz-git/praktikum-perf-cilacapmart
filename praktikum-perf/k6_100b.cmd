@echo off
cd /d D:\praktikum\cilacapmart-target\praktikum-perf
D:\tools\k6\k6.exe run -e VU_MAKS=100 perf.js > hasil\k6-100.log 2>&1
set RC=%ERRORLEVEL%
type hasil\k6-100.log
echo.
echo EXITCODE=%RC%
