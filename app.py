import streamlit as st
import pandas as pd
import altair as alt
import plotly.express as px
import plotly.io as pio
from auth import require_login

# ======================= KONFIGURASI APLIKASI =======================
st.set_page_config(
    page_title="Dashboard Penjualan",
    layout="wide",
    page_icon="gambar2.png"
)

# ======================= AUTH CHECK =======================
authenticator = require_login()

st.markdown(
    """
    <style>
    /* App background */
    .stApp {
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background-color: #111827;
    }

    section[data-testid="stSidebar"] * {
        color: #e5e7eb;
    }

    /* Header text */
    h2, h3 {
        color: #111827;
    }

    /* Metric card */
    div[data-testid="metric-container"] {
        background-color: white;
        border-radius: 14px;
        padding: 14px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    }

    /* Success / info box */
    div.stAlert {
        border-radius: 12px;
    }

    [data-testid="stSubheader"] {
        font-size: 18px !important;
        font-weight: 600;
        margin-top: 14px;
        margin-bottom: 6px;
        color: #111827;
    }

    /* Caption */
    [data-testid="stCaption"] {
        font-size: 13px;
        color: #6b7280;
    }
    </style>
    """,
    unsafe_allow_html=True
)
st.markdown(
    """
    <style>
    div[data-baseweb="select"] > div {
        background-color:#eef2ff;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ======================= SIDEBAR NAVIGASI =======================
with st.sidebar:
    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        st.image("logo2.png", width=52)
    st.markdown(
        """
        <div style="padding:2px 10px 0px 10px;text-align:center">
            <h4 style="font-size:16px; font-weight:600">
                Dashboard Penjualan
            </h4>
            <p style="font-size:12px; color:#9ca3af">
                CV Peci Batik Jogokariyan
            </p>
        </div>
        <br>
        """,
        unsafe_allow_html=True
    )
    
    
    page = st.radio(
        "Navigasi",
        [
            "Dashboard",
            "Tren Penjualan",
            "Performa Toko",
            "Analisis Motif"
        ],
        label_visibility="collapsed"
    )


    st.markdown("<hr style='background-color:#e5e7eb'>", unsafe_allow_html=True)
    st.caption("© 2025 CV Peci Batik Jogokariyan")
    st.markdown("""
    <style>
    /* Logout button */
    button[kind="secondary"] {
        width: 100%;
        border-radius: 10px;
        border-color: #e5e7eb;
        background: #111827;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

    authenticator.logout("Logout", "sidebar")

# ======================= KONFIGURASI GOOGLE SHEET =======================
SHEET_ID = "1JXOwbQ1cAz6jvtjgIblV4FgTA-CRzRSb"

GID_TOTAL = "239631923"
GID_PER_TAHUN = {
    "2023": "1808630064",
    "2024": "420911058",
    "2025": "992278618"
}
GID_PERFORMA_TOKO = "1469969731"

# ======================= KONFIGURASI GOOGLE SHEET MOTIF =======================
SHEET_MOTIF_GAWE = "1r-2z5IGh-qgWPklIFglHhLhAmjMg04MK"
SHEET_MOTIF_GABUNGAN = "1vRtEW7ufrx3SZqcAYucAkgHKLm56grpv"

GID_MOTIF_1="1265878009"
GID_MOTIF_2="8321175"

@st.cache_data(ttl=5)
def load_data(gid, header_row=2):
    url = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={gid}"
    return pd.read_csv(url, header=header_row)

@st.cache_data(ttl=5)
def load_data_motif(sheet_id, gid=None, header_row=0):
    if gid:
        url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv&gid={gid}"
    else:
        url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/export?format=csv"
    return pd.read_csv(url, header=header_row)
# ======================= HEADER =======================
col_title, col_logo = st.columns([9,1])

with col_title: 
    st.markdown(
        """
        <div style = "padding-left:60px; margin-top: -50px;">
            <h2 style='font-size:25px; font-weight:650; margin-bottom:0; text-align :left'>
            Dashboard Penjualan CV Peci Batik Jogokariyan
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )
    
# ======================= LOAD DATA UTAMA =======================
df = load_data(GID_TOTAL)
df.columns = df.columns.str.strip()
df = df.dropna(subset=["TAHUN"])
df = df[~df["TAHUN"].astype(str).str.contains("GRAND", case=False)]
df["TAHUN"] = df["TAHUN"].astype(str)
df[["ONLINE", "OFFLINE", "TOTAL"]] = df[["ONLINE", "OFFLINE", "TOTAL"]].apply(
    pd.to_numeric, errors="coerce"
).fillna(0)

left, center, right = st.columns([0.5, 7, 0.5])

# =====================================================================
# ======================= PAGE 1 — DASHBOARD ===========================
# =====================================================================
with center:
    st.markdown(
        """
        <style>
        div[data-testid="stMarkdown"] .kpi-card {
            background: #ffffff !important;
            padding:20px 24px !important;
            border-radius:14px !important;
            border:1.8px solid #d1d5db !important;
            box-shadow:0 3px 12px rgba(0,0,0,0.05) !important;
        }

        div[data-testid="stMarkdown"] .kpi-title {
            font-size:14px !important;
            font-weight:600 !important;
            color:#6b7280 !important;
            margin-bottom: -5px;
        }

        div[data-testid="stMarkdown"] .kpi-value {
            font-size:25px !important;
            font-weight:700 !important;
            color:#111827 !important;
        }

        div[data-testid="stMarkdown"] .kpi-sub {
            font-size:12px !important;
            color:#9ca3af !important;
            margin-top: -2px;
        }
        </style>
    """
    , unsafe_allow_html=True)
    
    if page == "Dashboard":

        col_filter, col_space = st.columns([1.5, 5.5])

        with col_filter:
            tahun = st.selectbox(
                "Pilih Tahun",
                ["Semua Tahun"] + df["TAHUN"].unique().tolist()
            )

        filtered_df = df if tahun == "Semua Tahun" else df[df["TAHUN"] == tahun]
        
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-title">Online</div>
                    <div class="kpi-value">{int(filtered_df['ONLINE'].sum()):,}</div>
                    <div class="kpi-sub">Total Penjualan Online</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-title">Offline</div>
                    <div class="kpi-value">{int(filtered_df['OFFLINE'].sum()):,}</div>
                    <div class="kpi-sub">Total Penjualan Offline</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col3:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-title">Total</div>
                    <div class="kpi-value">{int(filtered_df['TOTAL'].sum()):,}</div>
                    <div class="kpi-sub">Akumulasi Penjualan</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        # col1, col2, col3 = st.columns([1.2,1.1,0.6])
        # col1.metric("🛍️ Online", f"{int(filtered_df['ONLINE'].sum()):,}")
        # col2.metric("🏪 Offline", f"{int(filtered_df['OFFLINE'].sum()):,}")
        # col3.metric("💰 Total", f"{int(filtered_df['TOTAL'].sum()):,}")
        # st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            f"<br><h3 style='font-size:18px; font-weight:600;'>"
            f"{'Perbandingan Online vs Offline per Tahun' if tahun == 'Semua Tahun' else f'Perbandingan Online vs Offline Tahun {tahun}'}"
            "</h3>",
            unsafe_allow_html=True
        )

        if tahun == "Semua Tahun":
            df_melt = df.melt(
                id_vars=["TAHUN"],
                value_vars=["ONLINE", "OFFLINE"],
                var_name="Jenis",
                value_name="Jumlah"
            )

            chart = (
                alt.Chart(df_melt)
                .mark_bar()
                .encode(
                    x="TAHUN:N",
                    y="Jumlah:Q",
                    color="Jenis:N",
                    tooltip=["TAHUN", "Jenis", "Jumlah"]
                )
            )
            st.altair_chart(chart, use_container_width=True)

        else:
        # grafik bulanan
            if tahun not in GID_PER_TAHUN:
                st.warning("📌 Data penjualan untuk tahun ini belum tersedia.")
                st.stop()
                
            df_bulan = load_data(GID_PER_TAHUN[tahun], 2)
            df_bulan.columns = df_bulan.columns.str.strip()
            df_bulan = df_bulan[~df_bulan["BULAN"].astype(str).str.contains("Total", case=False)]

            for col in ["ONLINE", "OFFLINE"]:
                if col in df_bulan.columns:
                    df_bulan[col] = pd.to_numeric(df_bulan[col], errors="coerce").fillna(0)

            bulan_order = [
                "Januari", "Februari", "Maret", "April", "Mei", "Juni",
                "Juli", "Agustus", "September", "Oktober", "November", "Desember"
            ]

            df_bulan["BULAN"] = pd.Categorical(
                df_bulan["BULAN"],
                categories=bulan_order,
                ordered=True
            )

            df_bulan_melt = df_bulan.melt(
                id_vars=["BULAN"],
                value_vars=["ONLINE", "OFFLINE"],
                var_name="Jenis",
                value_name="Jumlah"
            )

            chart = (
                alt.Chart(df_bulan_melt)
                .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4)
                .encode(
                    x=alt.X("BULAN:N", sort=bulan_order, title="Bulan"),
                    y=alt.Y("Jumlah:Q", title="Jumlah Penjualan"),
                    color=alt.Color("Jenis:N", title="Jenis"),
                    tooltip=["BULAN", "Jenis", "Jumlah"]
                )

            )
            st.altair_chart(chart, use_container_width=True)

# ======================= INSIGHT OFFLINE VS ONLINE =======================

        online = filtered_df["ONLINE"].sum()
        offline = filtered_df["OFFLINE"].sum()
        total = online + offline

        if total > 0:
            online_pct = online / total * 100
            offline_pct = offline / total * 100
            selisih = abs(online - offline)

            if online > offline:
                dominan = "penjualan online"
                detail = "menjadi media dengan kontribusi terbesar"
            elif offline > online:
                dominan = "penjualan offline"
                detail = "masih mendominasi"
            else:
                dominan = "penjualan online dan offline"
                detail = "memiliki kontribusi yang seimbang"

            insight = (
                f"Pada periode {tahun}, {dominan} {detail} "
                f"yaitu {max(online_pct, offline_pct):.1f}% "
                f"dari total penjualan. Selisih antara penjualan online dan offline "
                f"mencapai {int(selisih):,} unit."
            )
        else:
            insight = "Data penjualan pada periode ini belum tersedia untuk dianalisis."

        st.info(insight)

# =====================================================================
# ======================= PAGE 2 — TREN PENJUALAN ======================
# =====================================================================
    elif page == "Tren Penjualan":

        st.markdown(
            "<h3 style='font-size:20px; font-weight:600;'> " \
            "Tren Total Penjualan per Tahun</h3>",
            unsafe_allow_html=True
        )

        st.caption(
        "Grafik menunjukkan perkembangan total penjualan dari tahun ke tahun "
        "untuk melihat kecenderungan peningkatan atau penurunan kinerja penjualan."
        )
        
        df_valid = df[df["TOTAL"] > 0]
        tahun_available = sorted(df_valid["TAHUN"].unique())
        df_tren = df_valid.sort_values("TAHUN")

        fig_tren = px.line(
            df_tren,
            x="TAHUN",
            y="TOTAL",
            markers=True,
            text="TOTAL"
        )
        fig_tren.update_xaxes(type="category")
        st.plotly_chart(fig_tren, use_container_width=True)

# ================= INSIGHT TREN TAHUNAN =================

        # Ambil hanya tahun yang memiliki data penuh
        df_tren_valid = df[df["TAHUN"].isin(["2024", "2025"])].sort_values("TAHUN")

        # Ambil nilai per tahun
        nilai_2024 = df_tren_valid[df_tren_valid["TAHUN"] == "2024"]["TOTAL"].values[0]
        nilai_2025 = df_tren_valid[df_tren_valid["TAHUN"] == "2025"]["TOTAL"].values[0]

        # Tentukan tren
        if nilai_2025 > nilai_2024:
            trend = "peningkatan"
        elif nilai_2025 < nilai_2024:
            trend = "penurunan"
        else:
            trend = "stagnan"

        # Insight final
        insight_tren = (
            "Analisis tren tahunan dilakukan pada tahun yang memiliki kelengkapan data bulanan, "
            "yaitu 2024 dan 2025. Dari perbandingan kedua tahun tersebut, "
            f"terlihat adanya {trend} penjualan dari {int(nilai_2024):,} unit pada "
            f"2024 menjadi {int(nilai_2025):,} unit pada 2025."
        )

        st.info(insight_tren)
        st.divider()

# ================= TREN BULANAN =================
        tahun_text = f"{tahun_available[0]}–{tahun_available[-1]}"
        st.markdown(
            f"<h3 style='font-size:20px; font-weight:600;'>"
            f"Tren Total Penjualan {tahun_text}"
            "</h3>",
            unsafe_allow_html=True
        )
        st.caption(
        "Grafik menampilkan perbandingan tren penjualan bulanan berdasarkan "
        "tahun yang dipilih untuk mengamati perbedaan pola dan fluktuasi penjualan."
        )

        bulanan_all = []
        for thn, gid in GID_PER_TAHUN.items():
            temp = load_data(gid, 2)
            temp.columns = temp.columns.str.strip()
            temp = temp[~temp["BULAN"].astype(str).str.contains("Total", case=False)]
            temp["TAHUN"] = thn
            # temp["TOTAL"] = pd.to_numeric(
            #     temp.get("TOTAL/BULAN", temp["TOTAL"]),
            #     errors="coerce"
            # ).fillna(0)
            if "TOTAL/BULAN" in temp.columns:
                temp["TOTAL"] = pd.to_numeric(
                    temp["TOTAL/BULAN"],
                    errors="coerce"
                ).fillna(0)
            elif "TOTAL" in temp.columns:
                temp["TOTAL"] = pd.to_numeric(
                    temp["TOTAL"],
                    errors="coerce"
                ).fillna(0)
            else:
                temp["TOTAL"] = 0

            bulanan_all.append(temp[["TAHUN", "BULAN", "TOTAL"]])

        df_bulanan = pd.concat(bulanan_all)

        fig_bulan = px.line(
            df_bulanan,
            x="BULAN",
            y="TOTAL",
            color="TAHUN",
            markers=True
        )
        st.plotly_chart(fig_bulan, use_container_width=True)

# ================= INSIGHT TREN BULANAN =================
        insight_list = []

        for thn in sorted(df_bulanan["TAHUN"].unique()):
            df_thn = df_bulanan[
            (df_bulanan["TAHUN"] == thn)&
            (df_bulanan["TOTAL"] > 0)
            ]

            # Skip tahun dengan data tidak lengkap (kurang dari 1)
            if df_thn.shape[0] < 1:
                continue

            bulan_tertinggi = df_thn.loc[df_thn["TOTAL"].idxmax()]
            bulan_terendah = df_thn.loc[df_thn["TOTAL"].idxmin()]

            insight_list.append(
                f"Tahun {thn}, penjualan tertinggi terjadi pada bulan "
                f"{bulan_tertinggi['BULAN']} "
                f"({int(bulan_tertinggi['TOTAL']):,} unit), "
                f"sedangkan penjualan terendah terjadi pada bulan "
                f"{bulan_terendah['BULAN']} "
                f"({int(bulan_terendah['TOTAL']):,} unit)."
            )

        st.success(" ".join(insight_list))

# =====================================================================
# ======================= PAGE 3 — PERFORMA TOKO =======================
# =====================================================================
    elif page == "Performa Toko":

        st.markdown(
            "<h3 style='font-size:20px; font-weight:600;'> " \
            "Performa Toko</h3>",
            unsafe_allow_html=True
        )
        st.caption(
        "Visualisasi menampilkan lima toko dengan total penjualan tertinggi "
        "sebagai dasar evaluasi kontribusi masing-masing toko terhadap penjualan."
        )

        df_toko = load_data(GID_PERFORMA_TOKO, 1)
        df_toko.columns = df_toko.columns.str.strip().str.lower()
        df_toko.rename(
            columns={"toko": "Toko", "total": "Total Penjualan"},
            inplace=True
        )
        df_toko["Total Penjualan"] = pd.to_numeric(
            df_toko["Total Penjualan"], errors="coerce"
        ).fillna(0)

        top5 = df_toko.sort_values(
            "Total Penjualan", ascending=False
        ).head(5)

        fig = px.bar(
            top5,
            x="Total Penjualan",
            y="Toko",
            orientation="h",
            text="Total Penjualan",
            color="Toko",
            color_discrete_sequence=px.colors.qualitative.Vivid,
            title="Top 5 Toko dengan Penjualan Tertinggi"
        )
        fig.update_layout(showlegend=False)
        st.plotly_chart(fig, use_container_width=True)


# ================= INSIGHT PERFORMA TOKO =================
        total_penjualan_semua = df_toko["Total Penjualan"].sum()
        kontribusi_top5 = top5["Total Penjualan"].sum()
        persentase_top5 = kontribusi_top5 / total_penjualan_semua * 100

        toko_terbaik = top5.iloc[0]

        insight_toko = (
            f"Lima toko dengan penjualan tertinggi menyumbang "
            f"{persentase_top5:.1f}% dari total keseluruhan penjualan, "
            f"menunjukkan bahwa penjualan masih terpusat pada beberapa toko utama yang berpotensi menimbulkan risiko ketergantungan distribusi. "
            f"Toko dengan performa tertinggi adalah {toko_terbaik['Toko']} "
            f"dengan total penjualan sebesar {int(toko_terbaik['Total Penjualan']):,} unit."
        )

        st.warning(insight_toko)
# =====================================================================
# ======================= PAGE 4 — ANALISIS MOTIF =====================
# =====================================================================
    elif page == "Analisis Motif":

        st.markdown(
            "<h3 style='font-size:20px; font-weight:600;'> " \
            "Analisis Motif</h3>",
            unsafe_allow_html=True
        )
        st.caption(
            "Visualisasi menampilkan distribusi penjualan berdasarkan motif "
            "untuk mengidentifikasi motif dengan kontribusi penjualan tertinggi."
        )
        
        cols1, cols2 =st.columns([1,2])
        with cols1:
            jenis_motif = st.selectbox(
                "Pilih Kategori Data Motif",
                ["Gawe Becik", "Gabungan Online & Offline"]
            )

        if jenis_motif == "Gawe Becik":
            df_motif = load_data_motif(SHEET_MOTIF_GAWE, GID_MOTIF_1)
        else:
            df_motif = load_data_motif(SHEET_MOTIF_GABUNGAN, GID_MOTIF_2)


        df_motif.columns = df_motif.columns.str.strip().str.lower()

        # pastikan kolom ada
        required_cols = ["motif", "jumlah"]
        missing = [c for c in required_cols if c not in df_motif.columns]
        if missing:
            st.error(f"Kolom tidak ditemukan: {missing}")
            st.stop()

        df_motif["jumlah"] = pd.to_numeric(df_motif["jumlah"], errors="coerce").fillna(0)

        # agregasi motif
        df_motif_grouped = (
            df_motif
            .groupby("motif", as_index=False)["jumlah"]
            .sum()
            .sort_values("jumlah", ascending=False)
        )

        # ambil top 10 
        df_motif_grouped = df_motif_grouped.head(10)

        fig_pie = px.pie(
        df_motif_grouped,
        names="motif",
        values="jumlah",
        hole=0.4
        )

        fig_pie.update_traces(textposition="inside", textinfo="percent+label")
        st.plotly_chart(fig_pie, use_container_width=True)

# ===========================INSIGHT ANALISIS MOTIF =================================================================

        motif_top = df_motif_grouped.iloc[0]

        # Hitung total seluruh penjualan motif (hanya data kategori terpilih)
        total_motif = df_motif_grouped["jumlah"].sum()

        # Hitung persentase kontribusi motif terlaris
        persentase_top = (motif_top["jumlah"] / total_motif) * 100

        st.info(
            f"Motif dengan penjualan tertinggi adalah **{motif_top['motif']}** "
            f"dengan total penjualan sebesar **{int(motif_top['jumlah']):,} unit** "
            f"atau **{persentase_top:.1f}%** dari 10 motif terlaris. "
            f"Menunjukkan preferensi konsumen yang paling dominan pada motif tersebut, "
            f"sehingga motif ini layak diprioritaskan pada produksi dan stok utama."
        )

# ======================= FOOTER =======================
    st.markdown(
        """
        ---
        Dashboard Penjualan CV Peci Batik Jogokariyan 
        Periode Data 2023 – 2025 | Sumber Data: Google Sheet
        """
    )
