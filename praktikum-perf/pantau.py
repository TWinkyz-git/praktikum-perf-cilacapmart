#!/usr/bin/env python
"""Jalankan JMeter sambil memantau /metrics tiap 3 detik. Usage: python pantau.py <label> <pengguna> <rampup> <durasi>"""
import json, os, subprocess, sys, threading, time, urllib.request

label, users, ramp, dur = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
JM = r"D:\tools\apache-jmeter-5.6.3\bin\jmeter.bat"
env = dict(os.environ, JAVA_HOME=r"D:\tools\jdk-21.0.13.1+2")
samples, stop = [], threading.Event()


def metrics():
    with urllib.request.urlopen("http://127.0.0.1:8080/metrics", timeout=3) as r:
        return json.loads(r.read().decode())


def poll():
    while not stop.is_set():
        try:
            samples.append((time.strftime("%H:%M:%S"), metrics()))
        except Exception:
            pass
        stop.wait(3)


t = threading.Thread(target=poll, daemon=True); t.start()
time.sleep(2)
cmd = [JM, "-n", "-t", "rencana.jmx", f"-Jpengguna={users}", f"-Jrampup={ramp}",
       f"-Jdurasi={dur}", "-l", f"hasil\\{label}.jtl", "-e", "-o", f"hasil\\{label}"]
subprocess.run(cmd, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(3); stop.set(); t.join(timeout=5)

with open(f"hasil/monitor-{label}.log", "w", encoding="utf-8") as f:
    for ts, d in samples:
        f.write(f"{ts} {json.dumps(d)}\n")

peak_p = max((d.get("pekerjaAktif", 0) for _, d in samples), default=0)
peak_d = max((d.get("dbAktif", 0) for _, d in samples), default=0)
last = samples[-1][1] if samples else {}
print(f"label={label} titik_monitor={len(samples)}")
print(f"puncak pekerjaAktif={peak_p} / poolPekerja={last.get('poolPekerja')}")
print(f"puncak dbAktif={peak_d} / poolDb={last.get('poolDb')}")
print(f"total={last.get('total')} ditolak={last.get('ditolak')}")
