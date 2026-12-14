// ========================================================================
// 1. IMPORT MODUL k6
// ========================================================================
import http from 'k6/http';
import { check, sleep } from 'k6';

// ========================================================================
// 2. KONFIGURASI ENVIRONMENT VARIABEL
// ========================================================================
const BASE = __ENV.BASE_URL || 'http://127.0.0.1:8080';
const VU_MAKS = Number(__ENV.VU_MAKS || 32);

// ========================================================================
// 3. PENGATURAN SKENARIO BEBAN & BATAS KELULUSAN (OPTIONS)
// ========================================================================
export const options = {
  stages: [
    { duration: '10s', target: VU_MAKS }, // Ramp-up
    { duration: '60s', target: VU_MAKS }, // Sustain
    { duration: '5s', target: 0 },        // Ramp-down
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    'http_req_duration{name:daftar}': ['p(95)<200'],
    'http_req_duration{name:detail}': ['p(95)<200'],
    'http_req_duration{name:pesanan}': ['p(95)<500'],
  },
};

// ========================================================================
// 4. ALUR PERILAKU PENGGUNA VIRTUAL (DEFAULT FUNCTION)
// ========================================================================
export default function () {
  // --- LANGKAH 1: Membuka Katalog Daftar Produk ---
  const daftar = http.get(`${BASE}/api/produk`, { tags: { name: 'daftar' } });
  check(daftar, { 'daftar produk 200': (r) => r.status === 200 });
  sleep(Math.random() + 0.5);

  // --- LANGKAH 2: Melihat Detail Salah Satu Produk ---
  const id = Math.floor(Math.random() * 5) + 1;
  const detail = http.get(`${BASE}/api/produk/${id}`, { tags: { name: 'detail' } });
  check(detail, { 'detail produk 200': (r) => r.status === 200 });
  sleep(Math.random() + 0.5);

  // --- LANGKAH 3: Membuat Pesanan Baru (Transaksi Tulis ke DB) ---
  const pesanan = http.post(
    `${BASE}/api/pesanan`,
    JSON.stringify({ produkId: id, jumlah: 1 }),
    { headers: { 'Content-Type': 'application/json' }, tags: { name: 'pesanan' } }
  );
  check(pesanan, { 'pesanan 201': (r) => r.status === 201 });
  sleep(Math.random() + 0.5);
}
