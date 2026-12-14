"""Rakit laporan REVISI 2: langkah kerja lengkap 4.2.2-4.2.9 + slot screenshot."""
import docx_helper
import bagian1a_v2
import bagian1b_v3
import bagian1c_v3
import bagian2

docx_helper.doc.save(docx_helper.OUT3)
print("TERSIMPAN:", docx_helper.OUT3)
print("gambar tertanam:", len(docx_helper.doc.inline_shapes))
print("tabel:", len(docx_helper.doc.tables))
