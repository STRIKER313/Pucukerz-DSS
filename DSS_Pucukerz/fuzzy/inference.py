from fuzzy.membership import fuzzifikasi
from fuzzy.rule_base import RULES


def hitung_inferensi(umur, per, roe, der):

    membership = fuzzifikasi(umur, per, roe, der)

    aturan_aktif = []

    total_alpha = 0.0
    total_alpha_z = 0.0

    for rule in RULES:

        alpha = min(

            membership["umur"][rule["umur"]],

            membership["per"][rule["per"]],

            membership["roe"][rule["roe"]],

            membership["der"][rule["der"]]

        )

        if alpha > 0:

            kontribusi = alpha * rule["z"]

            aturan_aktif.append({

                "id": rule["id"],

                "umur": rule["umur"],

                "per": rule["per"],

                "roe": rule["roe"],

                "der": rule["der"],

                "label": rule["label"],

                "alpha": alpha,

                "z": rule["z"],

                "kontribusi": kontribusi

            })

            total_alpha += alpha
            total_alpha_z += kontribusi

    if total_alpha == 0:
        skor = 50
    else:
        skor = total_alpha_z / total_alpha

    return {

        "membership": membership,

        "aturan_aktif": aturan_aktif,

        "total_alpha": total_alpha,

        "total_alpha_z": total_alpha_z,

        "skor": skor

    }