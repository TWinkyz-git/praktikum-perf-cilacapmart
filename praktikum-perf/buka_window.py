#!/usr/bin/env python
"""Buka jendela console baru (Windows) menjalankan sebuah file .cmd.
Usage: python buka_window.py <judul> <path-cmd-file>
Mencetak PID proses cmd agar jendelanya bisa ditemukan lewat list_windows."""
import subprocess, sys

judul, file = sys.argv[1], sys.argv[2]
p = subprocess.Popen(
    ["cmd.exe", "/c", "title " + judul + " && call " + file + " & pause"],
    creationflags=subprocess.CREATE_NEW_CONSOLE,
)
print("PID", p.pid, "TITLE", judul)
