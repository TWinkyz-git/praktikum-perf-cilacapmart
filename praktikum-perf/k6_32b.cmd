@echo off
cd /d D:\praktikum\cilacapmart-target\praktikum-perf
D:\tools\k6\k6.exe run perf.js > hasil\k6-32.log 2>&1
set RC=%ERRORLEVEL%
type hasil\k6-32.log
echo.
echo EXITCODE=%RC%
