"""Rakit laporan REVISI (dokumen baru; laporan lama tidak disentuh)."""
import docx_helper
import bagian1a_v2
import bagian1b_v2
import bagian2

docx_helper.doc.save(docx_helper.OUT2)
print("TERSIMPAN:", docx_helper.OUT2)
print("gambar tertanam:", len(docx_helper.doc.inline_shapes))
print("tabel:", len(docx_helper.doc.tables))
