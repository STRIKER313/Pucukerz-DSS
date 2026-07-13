from pprint import pprint

from fuzzy.inference import hitung_inferensi
from fuzzy.classifier import klasifikasi_skor
from fuzzy.explanation import buat_penjelasan

hasil_inferensi = hitung_inferensi(
    umur=28,
    per=22,
    roe=14,
    der=1.2
)

hasil_klasifikasi = klasifikasi_skor(
    hasil_inferensi["skor"]
)

penjelasan = buat_penjelasan(
    hasil_inferensi,
    hasil_klasifikasi
)

print("===== HASIL INFERENSI =====")
pprint(hasil_inferensi)

print()

print("===== HASIL KLASIFIKASI =====")
pprint(hasil_klasifikasi)

print()

print("===== PENJELASAN =====")
print(penjelasan)