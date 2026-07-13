def buat_penjelasan(hasil_inferensi, hasil_klasifikasi):

    membership = hasil_inferensi["membership"]
    aturan = hasil_inferensi["aturan_aktif"]
    skor = hasil_inferensi["skor"]

    umur = max(membership["umur"], key=membership["umur"].get)
    per = max(membership["per"], key=membership["per"].get)
    roe = max(membership["roe"], key=membership["roe"].get)
    der = max(membership["der"], key=membership["der"].get)

    umur_text = {
        "Muda": "Investor berada pada kategori Muda sehingga memiliki toleransi risiko yang relatif tinggi.",
        "Mapan": "Investor berada pada kategori Mapan sehingga memiliki profil risiko yang cenderung seimbang.",
        "Pensiun": "Investor berada pada kategori Pensiun sehingga lebih mengutamakan stabilitas investasi."
    }

    per_text = {
        "Murah": "Valuasi PER berada pada kategori Murah sehingga harga saham relatif menarik.",
        "Wajar": "Valuasi PER berada pada kategori Wajar sehingga harga saham masih berada dalam kisaran normal.",
        "Mahal": "Valuasi PER berada pada kategori Mahal sehingga saham diperdagangkan pada valuasi yang cukup tinggi."
    }

    roe_text = {
        "Rendah": "ROE berada pada kategori Rendah sehingga kemampuan perusahaan menghasilkan laba masih kurang optimal.",
        "Sedang": "ROE berada pada kategori Sedang sehingga profitabilitas perusahaan dinilai cukup baik.",
        "Tinggi": "ROE berada pada kategori Tinggi sehingga perusahaan sangat efisien dalam menghasilkan laba."
    }

    der_text = {
        "Aman": "DER berada pada kategori Aman sehingga tingkat utang perusahaan relatif rendah.",
        "Wajar": "DER berada pada kategori Wajar sehingga struktur permodalan masih dalam batas yang sehat.",
        "Bahaya": "DER berada pada kategori Bahaya sehingga risiko finansial perusahaan cukup tinggi."
    }

    penjelasan = (
        f"{umur_text[umur]} "
        f"{per_text[per]} "
        f"{roe_text[roe]} "
        f"{der_text[der]} "
        f"Sebanyak {len(aturan)} aturan fuzzy aktif digunakan pada proses inferensi. "
        f"Melalui metode Sugeno Weighted Average diperoleh skor akhir sebesar {skor:.2f}. "
        f"Berdasarkan hasil tersebut, sistem memberikan rekomendasi **{hasil_klasifikasi['label']}**."
    )

    return penjelasan