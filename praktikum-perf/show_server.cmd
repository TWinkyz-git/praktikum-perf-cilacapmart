@echo off
cd /d D:\praktikum\cilacapmart-target
set JAVA_HOME=D:\tools\jdk-21.0.13.1+2
echo === Menjalankan layanan target (konfigurasi bawaan) ===
call build\install\cilacapmart-target\bin\cilacapmart-target.bat
