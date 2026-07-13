import time
import pandas as pd
import streamlit as st
import altair as alt

from fuzzy.rule_base import RULES
from fuzzy.inference import hitung_inferensi
from fuzzy.classifier import klasifikasi_skor
from fuzzy.explanation import buat_penjelasan

st.set_page_config(
    page_title="Pucukerz",
    page_icon="📈",
    layout="wide"
)

st.markdown("""
<style>

.block-container{
    padding-top:2rem;
}

.metric-card{
    background:#f8f9fa;
    padding:20px;
    border-radius:15px;
    border:1px solid #e6e6e6;
}

.title-center{
    text-align:center;
}

.small{
    color:#666;
    font-size:15px;
}

.rule-title{
    font-size:22px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
    """
<div class="title-center">

# 📈 PUCUKERZ

### Hybrid Knowledge-Based Decision Support System

Membantu investor pemula menentukan keputusan investasi saham menggunakan
**Fuzzy Inference System Sugeno Orde-0**

</div>
""",
    unsafe_allow_html=True
)

def tampilkan_footer():
    st.markdown("<br><br><br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div style="text-align:center; line-height:1.8">
            <h3>📈 Pucukerz v2.0</h3>
            Hybrid Knowledge-Based Decision Support System<br>
            Fuzzy Inference System (Sugeno Orde-0)<br>
            Daniel x Robert
        </div>
        """,
        unsafe_allow_html=True
    )

with st.sidebar:

    st.success("Masukkan parameter investor.")

    st.caption(
        "Gunakan data fundamental perusahaan yang ingin dianalisis."
    )

    umur = st.slider(
        "Umur Investor",
        min_value=17,
        max_value=80,
        value=28
    )

    per = st.slider(
        "Price Earnings Ratio (PER)",
        min_value=0.0,
        max_value=50.0,
        value=22.0,
        step=0.5
    )

    roe = st.slider(
        "Return on Equity (ROE)",
        min_value=0.0,
        max_value=50.0,
        value=14.0,
        step=0.5
    )

    der = st.slider(
        "Debt to Equity Ratio (DER)",
        min_value=0.0,
        max_value=5.0,
        value=1.2,
        step=0.1
    )

    if "analisis" not in st.session_state:
        st.session_state.analisis = False

    if st.button(
        "🧠 Analisis Saham",
        use_container_width=True
    ):
        st.session_state.analisis = True

    st.markdown("---")

    st.markdown(
        """
    ### Contoh Data

    Umur : **28**

    PER : **22**

    ROE : **14**

    DER : **1.2**
    """
    )

    st.markdown("---")

    st.caption(
        "Pucukerz menggunakan metode Fuzzy Inference System Sugeno Orde-0 dengan Knowledge Base berisi 81 aturan."
    )

st.markdown("## ⚙ Informasi Sistem")

c1, c2, c3, c4 = st.columns(4)

c1.info(
    "**Metode**\n\nSugeno Orde-0"
)

c2.info(
    f"**Knowledge Base**\n\n{len(RULES)} Rule"
)

c3.info(
    "**Membership**\n\nTrapesium & Segitiga"
)

c4.info(
    "**Defuzzifikasi**\n\nWeighted Average"
)

st.markdown("---")

if not st.session_state.analisis:

    st.info(
        "Masukkan parameter investor dan data fundamental saham pada sidebar, kemudian tekan tombol Analisis Saham."
    )

    tampilkan_footer()

    st.stop()

with st.spinner("Menjalankan Fuzzy Inference System..."):

    time.sleep(1)

hasil = hitung_inferensi(
    umur,
    per,
    roe,
    der
)

klasifikasi = klasifikasi_skor(
    hasil["skor"]
)

penjelasan = buat_penjelasan(
    hasil,
    klasifikasi
)

skor = hasil["skor"]

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "📊 Ringkasan",
        "🧠 Membership",
        "⚙ Rule Aktif",
        "📐 Perhitungan Sugeno",
        "📚 Knowledge Base"
    ]
)

with tab1:

    st.subheader("📊 Hasil Analisis Investasi")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "Skor Investasi",
            f"{skor:.2f}"
        )

    with c2:
        st.metric(
            "Rekomendasi",
            f"{klasifikasi['emoji']} {klasifikasi['label']}"
        )

        st.success(
            klasifikasi["pesan"]
        )

    with c3:
        st.metric(
            "Rule Aktif",
            len(hasil["aturan_aktif"])
        )

    st.write(f"Persentase Kelayakan : **{skor:.2f}%**")

    st.progress(
        min(skor / 100, 1.0)
    )

    st.markdown("---")

    st.subheader("💬 Explanation Facility")

    st.info(
        penjelasan
    )

    st.markdown("### Kesimpulan Sistem")

    st.success(
        f"""
    Berdasarkan hasil inferensi fuzzy,
    sistem memberikan rekomendasi
    **{klasifikasi['label']}**
    dengan skor
    **{skor:.2f}**.
    """
    )

    st.markdown("---")

    st.subheader("📋 Ringkasan Proses DSS")

    ringkasan = pd.DataFrame(
        [
            {
                "Jumlah Input": 4,
                "Rule Aktif": str(len(hasil["aturan_aktif"])),
                "Metode": "Sugeno Orde-0",
                "Skor": round(skor, 2),
                "Keputusan": klasifikasi["label"]
            }
        ]
    )

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Jumlah Input**")
        st.write("4")

        st.write("**Rule Aktif**")
        st.write(len(hasil["aturan_aktif"]))

        st.write("**Metode**")
        st.write("Sugeno Orde-0")

    with col2:
        st.write("**Skor**")
        st.write(f"{skor:.2f}")

        st.write("**Keputusan**")
        st.write(klasifikasi["label"])

        st.write("**Defuzzifikasi**")
        st.write("Weighted Average")

with tab2:

    st.subheader("Nilai μ")

    for nama_variabel, nilai in hasil["membership"].items():

        st.markdown(f"### {nama_variabel.upper()}")

        penjelasan_variabel = {
            "umur": "Menentukan profil risiko investor.",
            "per": "Mengukur tingkat valuasi saham.",
            "roe": "Mengukur kemampuan perusahaan menghasilkan laba.",
            "der": "Mengukur tingkat utang perusahaan."
        }

        st.caption(
            penjelasan_variabel[nama_variabel]
        )

        df = pd.DataFrame(
            {
                "Kategori": list(nilai.keys()),
                "Nilai μ": [
                    round(v, 4)
                    for v in nilai.values()
                ]
            }
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        aktif = [
            (kategori, derajat)
            for kategori, derajat in nilai.items()
            if derajat > 0
        ]

        if len(aktif) > 1:

            teks = ", ".join(
                [
                    f"**{kategori} ({derajat:.2f})**"
                    for kategori, derajat in aktif
                ]
            )

            st.info(
                f"Nilai **{nama_variabel.upper()}** berada pada daerah transisi sehingga memiliki lebih dari satu derajat keanggotaan. "
                f"Dalam kasus ini sistem menganggap data termasuk ke dalam kategori {teks}. "
                "Hal ini merupakan karakteristik utama Fuzzy Logic yang memungkinkan satu nilai menjadi anggota beberapa himpunan sekaligus."
            )

        chart = (
            alt.Chart(df)
            .mark_bar()
            .encode(
                x=alt.X(
                    "Nilai μ:Q",
                    scale=alt.Scale(domain=[0, 1])
                ),
                y=alt.Y(
                    "Kategori:N",
                    sort=None
                )
            )
            .properties(
                height=150
            )
        )

        st.altair_chart(
            chart,
            use_container_width=True
        )

with tab3:

    st.subheader("Rule yang Aktif")

    if len(hasil["aturan_aktif"]) == 0:

        st.warning("Tidak ada rule yang aktif.")

    else:
        df_rule = pd.DataFrame(
            [
                {
                    "Rule": r["id"],
                    "Umur": r["umur"],
                    "PER": r["per"],
                    "ROE": r["roe"],
                    "DER": r["der"],
                    "Alpha": round(r["alpha"], 3),
                    "Z": r["z"],
                    "Kontribusi": round(r["kontribusi"], 3)
                }
                for r in hasil["aturan_aktif"]
            ]
        )

        st.dataframe(
            df_rule,
            use_container_width=True,
            hide_index=True
        )

with tab4:

    st.subheader("Perhitungan Defuzzifikasi Sugeno")

    st.write(
        "Nilai akhir dihitung menggunakan metode **Weighted Average** "
        "dengan rumus berikut."
    )

    st.latex(
        r"Score = \frac{\sum (\alpha_i \times Z_i)}{\sum \alpha_i}"
    )

    if hasil["aturan_aktif"]:

        pembilang = " + ".join(
            [
                f"({r['alpha']:.2f}\\times{r['z']})"
                for r in hasil["aturan_aktif"]
            ]
        )

        penyebut = " + ".join(
            [
                f"{r['alpha']:.2f}"
                for r in hasil["aturan_aktif"]
            ]
        )

        st.latex(
            rf"Score = \frac{{{pembilang}}}{{{penyebut}}}"
        )

        st.latex(
            rf"Score = \frac{{{hasil['total_alpha_z']:.2f}}}{{{hasil['total_alpha']:.2f}}}"
        )

        st.latex(
            rf"Score = {hasil['skor']:.2f}"
        )

        st.success(
            f"Skor akhir hasil defuzzifikasi adalah {hasil['skor']:.2f}."
        )

    st.markdown("### Langkah Perhitungan")

    for nomor, rule in enumerate(hasil["aturan_aktif"], start=1):

        st.write(
            f"""
    Rule {nomor}

    α = {rule['alpha']:.2f}

    Z = {rule['z']}

    α × Z = {rule['kontribusi']:.2f}
    """
        )

    st.markdown("### Kontribusi Setiap Rule")

    df = pd.DataFrame(
        [
            {
                "Rule": r["id"],
                "Alpha": round(r["alpha"], 4),
                "Z": r["z"],
                "Alpha × Z": round(r["kontribusi"], 4)
            }
            for r in hasil["aturan_aktif"]
        ]
    )

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

with tab5:

    st.subheader("Knowledge Base")

    st.write(
        "Seluruh aturan IF-THEN yang digunakan oleh mesin inferensi."
    )

    col1, col2 = st.columns([2, 1])

    with col1:

        cari = st.text_input(
            "Cari Rule"
        )

    with col2:

        filter_label = st.selectbox(
            "Filter Rekomendasi",
            [
                "Semua",
                "Strong Buy",
                "Buy",
                "Hold",
                "Sell",
                "Strong Sell"
            ]
        )

    df_rules = pd.DataFrame(RULES)

    jumlah_total = len(df_rules)

    if filter_label != "Semua":

        df_rules = df_rules[
            df_rules["label"] == filter_label
        ]

    if cari:    
        df_rules = df_rules[
            df_rules.astype(str)
            .apply(
                lambda x: x.str.contains(
                    cari,
                    case=False
                )
            )
            .any(axis=1)
        ]

    jumlah_filter = len(df_rules)

    c1, c2 = st.columns(2)

    c1.metric(
        "Rule Ditampilkan",
        jumlah_filter
    )

    c2.metric(
        "Total Knowledge Base",
        jumlah_total
    )

    df_rules = df_rules[
        [
            "id",
            "umur",
            "per",
            "roe",
            "der",
            "label",
            "z"
        ]
    ]

    df_rules = df_rules.rename(
        columns={
            "id": "Rule",
            "umur": "Umur",
            "per": "PER",
            "roe": "ROE",
            "der": "DER",
            "label": "Rekomendasi",
            "z": "Nilai Z"
        }
    )

    st.dataframe(
        df_rules,
        use_container_width=True,
        hide_index=True 
    )

st.markdown("---")

tampilkan_footer()
