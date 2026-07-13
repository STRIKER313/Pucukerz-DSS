def klasifikasi_skor(skor):

    if skor <= 20:
        return {
            "label": "Strong Sell",
            "warna": "red",
            "emoji": "🔴",
            "pesan": "Sangat Direkomendasikan Jual"
        }

    if skor <= 40:
        return {
            "label": "Sell",
            "warna": "orange",
            "emoji": "🟠",
            "pesan": "Direkomendasikan Jual"
        }

    if skor <= 60:
        return {
            "label": "Hold",
            "warna": "gold",
            "emoji": "🟡",
            "pesan": "Pertahankan / Wait and See"
        }

    if skor <= 80:
        return {
            "label": "Buy",
            "warna": "green",
            "emoji": "🟢",
            "pesan": "Direkomendasikan Beli"
        }

    return {
        "label": "Strong Buy",
        "warna": "blue",
        "emoji": "🔵",
        "pesan": "Sangat Direkomendasikan Beli"
    }