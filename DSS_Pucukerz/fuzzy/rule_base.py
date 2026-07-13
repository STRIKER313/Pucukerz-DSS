from itertools import product


UMUR = ["Muda", "Mapan", "Pensiun"]
PER = ["Murah", "Wajar", "Mahal"]
ROE = ["Rendah", "Sedang", "Tinggi"]
DER = ["Aman", "Wajar", "Bahaya"]


SINGLETON = {
    "Strong Sell": 15,
    "Sell": 30,
    "Hold": 50,
    "Buy": 75,
    "Strong Buy": 95
}


def rekomendasi(umur, per, roe, der):

    if roe == "Rendah" and der == "Bahaya":
        return "Strong Sell"

    if roe == "Rendah":
        if der == "Wajar":
            return "Sell"
        if der == "Aman":
            return "Hold" if per == "Murah" else "Sell"

    if roe == "Sedang":

        if der == "Bahaya":
            return "Sell"

        if der == "Wajar":

            if per == "Murah":
                return "Buy" if umur != "Pensiun" else "Strong Buy"

            if per == "Wajar":
                return "Hold"

            return "Sell"

        if der == "Aman":

            if per == "Murah":
                return "Buy" if umur != "Pensiun" else "Strong Buy"

            if per == "Wajar":
                return "Buy"

            return "Hold"

    if roe == "Tinggi":

        if der == "Bahaya":
            return "Hold"

        if der == "Wajar":

            if per == "Murah":
                return "Strong Buy"

            if per == "Wajar":
                return "Buy"

            return "Buy" if umur == "Muda" else "Hold"

        if der == "Aman":

            if per == "Murah":
                return "Strong Buy"

            if per == "Wajar":
                return "Strong Buy"

            return "Buy" if umur == "Muda" else "Hold"

    return "Hold"


def generate_rule_base():

    rules = []

    nomor = 1

    for umur, per, roe, der in product(
        UMUR,
        PER,
        ROE,
        DER
    ):

        label = rekomendasi(
            umur,
            per,
            roe,
            der
        )

        rules.append({

            "id": f"R{nomor:03}",

            "umur": umur,

            "per": per,

            "roe": roe,

            "der": der,

            "label": label,

            "z": SINGLETON[label]

        })

        nomor += 1

    return rules


RULES = generate_rule_base()