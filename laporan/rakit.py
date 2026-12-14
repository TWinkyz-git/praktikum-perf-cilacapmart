"""Rakit seluruh bagian menjadi satu file .docx."""
import docx_helper
import bagian1
import bagian2

docx_helper.doc.save(docx_helper.OUT)
print("TERSIMPAN:", docx_helper.OUT)
print("jumlah gambar tertanam:", len(docx_helper.doc.inline_shapes))
print("jumlah tabel:", len(docx_helper.doc.tables))
