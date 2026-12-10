from pathlib import Path

import streamlit as st

from components.auth import require_login
from components.sidebar import show_sidebar

APP_DIR = Path(__file__).resolve().parents[1]
MANUAL_PATH = APP_DIR / "data" / "Manual_Book.pdf"

st.set_page_config(
    page_title="FAQ",
    page_icon=":material/help_outline:",
    layout="wide",
)

require_login()
show_sidebar(active_page="FAQ")

FAQ_ITEMS = [
    {
        "category": "Tentang penelitian",
        "question": "Apa tujuan dari website ini?",
        "answer": (
            "Website ini dikembangkan sebagai bagian dari penelitian tugas "
            "akhir untuk mengelompokkan wilayah kabupaten/kota di Indonesia "
            "berdasarkan karakteristik dampak tanah longsor. Hasilnya membantu "
            "pengguna memahami persamaan dan perbedaan dampak antarwilayah "
            "sebagai bahan pertimbangan dalam analisis dan penentuan prioritas "
            "mitigasi bencana."
        ),
    },
    {
        "category": "Tentang penelitian",
        "question": "Data apa saja yang digunakan?",
        "answer": (
            "Data utama bersumber dari Data dan Informasi Bencana Indonesia "
            "(DIBI) yang dikelola oleh BNPB, dengan rentang 1 Januari 2014 "
            "sampai 31 Desember 2025. Variabel menggambarkan dampak tanah "
            "longsor, seperti jumlah korban meninggal, hilang, luka-luka, "
            "mengungsi, serta kerusakan rumah dan fasilitas umum. Data "
            "diagregasikan pada tingkat kabupaten/kota sesuai kebutuhan analisis."
        ),
    },
    {
        "category": "Tentang penelitian",
        "question": "Apa yang dimaksud dengan clustering?",
        "answer": (
            "Clustering adalah teknik unsupervised learning untuk "
            "mengelompokkan data berdasarkan kemiripan karakteristiknya. "
            "Dalam penelitian ini, teknik tersebut digunakan untuk mencari "
            "wilayah dengan pola dampak tanah longsor yang serupa, tanpa "
            "label kelompok yang ditentukan sebelumnya."
        ),
    },
    {
        "category": "Edukasi tanah longsor",
        "question": "Apa itu tanah longsor?",
        "answer": (
            "Tanah longsor adalah pergerakan massa tanah, batuan, atau "
            "material lain menuruni lereng. Kejadian dan dampaknya dapat "
            "berbeda antarwilayah, sehingga informasi kondisi setempat tetap "
            "perlu diperhatikan."
        ),
    },
    {
        "category": "Edukasi tanah longsor",
        "question": "Apa yang dimaksud dengan bahaya tanah longsor?",
        "answer": (
            "Bahaya tanah longsor merujuk pada potensi kejadian longsor yang "
            "dapat mengancam manusia, bangunan, atau lingkungan. Bahaya tidak "
            "sama dengan dampak yang sudah tercatat. Aplikasi ini "
            "mengelompokkan wilayah berdasarkan data dampak, bukan menghitung "
            "bahaya atau tingkat risiko longsor."
        ),
    },
    {
        "category": "Edukasi tanah longsor",
        "question": "Apa saja faktor yang dapat berkaitan dengan tanah longsor?",
        "answer": (
            "Kondisi lereng, hujan, jenis tanah atau batuan, dan perubahan "
            "penggunaan lahan dapat berkaitan dengan kejadian longsor. Namun, "
            "faktor-faktor tersebut bukan variabel yang digunakan untuk "
            "clustering pada aplikasi ini; hasilnya tidak menjelaskan "
            "penyebab suatu kejadian."
        ),
    },
    {
        "category": "Edukasi tanah longsor",
        "question": "Apa yang sebaiknya dilakukan jika ada informasi potensi longsor?",
        "answer": (
            "Utamakan keselamatan, ikuti arahan petugas dan informasi resmi "
            "dari BPBD atau pemerintah setempat, serta jangan mendekati area "
            "yang dinyatakan berbahaya. FAQ ini bersifat edukatif dan bukan "
            "pengganti instruksi tanggap darurat dari pihak berwenang."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Variabel apa yang digunakan untuk mengelompokkan wilayah?",
        "answer": (
            "Aplikasi menggunakan empat indikator dampak per kabupaten/kota: "
            "Jumlah Korban Meninggal, Jiwa Terdampak, Total Rumah Rusak, dan "
            "Total Fasilitas Umum Rusak. Nilai indikator dihitung dari kolom "
            "dampak pada dataset, lalu digunakan untuk membandingkan pola "
            "antarwilayah."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Bagaimana indikator dampak tersebut dihitung?",
        "answer": (
            "Jumlah Korban Meninggal berasal dari kolom Meninggal. Jiwa "
            "Terdampak dijumlahkan dari data Menderita dan/atau Mengungsi, "
            "Luka / Sakit, serta Hilang. Total Rumah Rusak menjumlahkan "
            "kerusakan rumah berat, sedang, dan ringan. Total Fasilitas Umum "
            "Rusak menjumlahkan kerusakan satuan pendidikan, rumah ibadat, "
            "fasilitas pelayanan kesehatan, kantor, dan jembatan. Data "
            "kemudian diagregasikan per kabupaten/kota untuk tahun yang dipilih."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Apakah Jiwa Terdampak selalu berarti jumlah orang unik?",
        "answer": (
            "Tidak selalu. Aplikasi menjumlahkan nilai pada kolom Menderita "
            "dan/atau Mengungsi, Luka / Sakit, serta Hilang sesuai struktur "
            "dataset. Jika kategori pada sumber data dapat saling tumpang "
            "tindih, hasil penjumlahan ini tidak otomatis menunjukkan jumlah "
            "orang unik. Perhatikan definisi dan pencatatan pada dataset yang "
            "digunakan."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Apa perbedaan bahaya, dampak, dan risiko bencana?",
        "answer": (
            "Bahaya adalah potensi kejadian yang dapat menimbulkan ancaman; "
            "dampak adalah akibat yang tercatat, seperti korban atau kerusakan; "
            "sedangkan risiko berkaitan dengan kemungkinan kerugian dengan "
            "mempertimbangkan bahaya, paparan, dan kerentanan. Aplikasi ini "
            "menganalisis kemiripan data dampak dan tidak menetapkan tingkat "
            "risiko resmi."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Apa itu normalisasi Min-Max?",
        "answer": (
            "Normalisasi Min-Max mengubah rentang nilai fitur agar sebanding "
            "sebelum clustering. Ini penting karena jumlah korban dan jumlah "
            "kerusakan bisa memiliki skala yang berbeda. Normalisasi tidak "
            "mengubah data sumber yang ditampilkan sebagai nilai dampak."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Apa arti medoid pada K-Medoids?",
        "answer": (
            "Medoid adalah salah satu data wilayah yang benar-benar ada dan "
            "dipilih sebagai wakil sebuah cluster. Wilayah lain dikelompokkan "
            "berdasarkan kemiripan karakteristiknya dengan kelompok tersebut."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Apa arti Noise pada hasil OPTICS?",
        "answer": (
            "Noise adalah wilayah yang oleh OPTICS tidak dimasukkan ke "
            "cluster mana pun berdasarkan struktur kepadatan dan parameter "
            "yang digunakan. Label Noise bukan berarti wilayah tersebut "
            "tidak mengalami longsor atau tidak memiliki dampak."
        ),
    },
    {
        "category": "Variabel dan istilah data",
        "question": "Apakah nomor cluster menunjukkan tingkat risiko?",
        "answer": (
            "Tidak. Nomor cluster hanya label pembeda. Aplikasi mengurutkan "
            "label cluster berdasarkan rata-rata fitur yang sudah dinormalisasi, "
            "tetapi urutan itu bukan kategori risiko resmi atau ukuran "
            "kerawanan bencana."
        ),
    },
    {
        "category": "Metode analisis",
        "question": "Algoritma apa yang digunakan?",
        "answer": (
            "Website ini menerapkan K-Medoids dan OPTICS. K-Medoids membentuk "
            "sejumlah cluster dengan medoid sebagai objek perwakilan. OPTICS "
            "menganalisis struktur kepadatan untuk menemukan kelompok dengan "
            "kepadatan berbeda dan menandai data yang tidak tergabung sebagai "
            "noise."
        ),
    },
    {
        "category": "Metode analisis",
        "question": "Bagaimana tahapan clustering dilakukan?",
        "answer": (
            "Secara umum, analisis dimulai dari pengumpulan data, pemeriksaan "
            "dan preprocessing, agregasi berdasarkan kabupaten/kota, "
            "normalisasi dengan Min-Max Scaling, penerapan algoritma, "
            "evaluasi hasil, lalu profiling dan visualisasi cluster melalui "
            "ringkasan statistik, grafik, tabel, dan peta."
        ),
    },
    {
        "category": "Metode analisis",
        "question": "Apa perbedaan K-Medoids dan OPTICS?",
        "answer": (
            "K-Medoids memerlukan jumlah cluster yang ditentukan sebagai "
            "parameter dan menggunakan medoid sebagai perwakilan cluster. "
            "OPTICS menganalisis struktur kepadatan untuk menemukan kelompok "
            "tanpa menentukan jumlah cluster secara langsung di awal. "
            "OPTICS juga dapat menandai wilayah yang tidak masuk cluster "
            "sebagai noise."
        ),
    },
    {
        "category": "Metode analisis",
        "question": "Bagaimana kualitas hasil clustering dinilai?",
        "answer": (
            "Kualitas dapat ditinjau menggunakan metrik evaluasi internal. "
            "Silhouette Score membandingkan kedekatan data dengan cluster "
            "sendiri dan cluster lain; nilai yang lebih tinggi umumnya lebih "
            "baik. Davies-Bouldin Index (DBI) membandingkan kemiripan dalam "
            "cluster dengan pemisahan antarkluster; nilai yang lebih rendah "
            "umumnya lebih baik. Interpretasinya tetap perlu mempertimbangkan "
            "algoritma dan struktur data."
        ),
    },
    {
        "category": "Metode analisis",
        "question": "Apakah hasil clustering menunjukkan penyebab tanah longsor?",
        "answer": (
            "Tidak. Penelitian ini mengelompokkan wilayah berdasarkan "
            "karakteristik dampak, bukan mengidentifikasi hubungan sebab-akibat "
            "atau faktor penyebab tanah longsor. Cluster menunjukkan kemiripan "
            "pola pada variabel yang dianalisis, bukan bukti bahwa suatu "
            "variabel menyebabkan dampak tertentu."
        ),
    },
    {
        "category": "Metode analisis",
        "question": "Apa manfaat hasil clustering bagi mitigasi bencana?",
        "answer": (
            "Hasilnya memberi gambaran wilayah dengan karakteristik dampak "
            "serupa dan dapat menjadi bahan pertimbangan awal untuk analisis "
            "lebih lanjut, penentuan prioritas kajian, serta perencanaan "
            "mitigasi dan kesiapsiagaan. Hasil clustering bukan penetapan "
            "tingkat risiko resmi dan tidak secara langsung menentukan "
            "kebijakan."
        ),
    },
    {
        "category": "Metode analisis",
        "question": "Apakah hasil clustering dapat dijadikan keputusan final?",
        "answer": (
            "Tidak. Hasil clustering merupakan informasi pendukung untuk "
            "eksplorasi dan analisis data. Hasilnya dapat dipertimbangkan "
            "sebagai langkah awal, tetapi tidak menggantikan kajian risiko "
            "bencana, verifikasi kondisi lapangan, atau keputusan instansi "
            "yang berwenang."
        ),
    },
    {
        "category": "Penggunaan aplikasi",
        "question": "Bagaimana cara menggunakan website ini?",
        "answer": (
            "Buka halaman Data untuk melihat dataset, kemudian buka halaman "
            "Clustering untuk memilih algoritma dan parameter yang tersedia. "
            "Jalankan proses clustering, lalu tinjau ringkasan cluster, "
            "statistik, grafik, tabel, dan visualisasi wilayah yang tersedia."
        ),
    },
    {
        "category": "Penggunaan aplikasi",
        "question": "Bagaimana cara menghubungi pengembang jika menemukan masalah?",
        "answer": (
            "Jika menemukan kendala penggunaan, kesalahan tampilan, atau hasil "
            "yang tidak sesuai, hubungi pengembang melalui kontak yang "
            "disediakan oleh pengelola aplikasi."
        ),
    },
]

st.markdown(
    """
    <style>
        .faq-intro {
            border-left: none;
            border: 1px solid rgba(148, 163, 184, 0.22);
            border-radius: 16px;
            background: rgba(15, 23, 42, 0.45);
            padding: 24px 26px;
            margin: 10px auto 24px;
            max-width: 1100px;
            text-align: center;
        }

        .faq-kicker {
            color: #3B82F6;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 1.2px;
            text-transform: uppercase;
            margin-bottom: 8px;
        }

        .faq-description {
            max-width: 760px;
            line-height: 1.7;
            opacity: 0.75;
            margin: 0 auto;
            text-align: center;
        }

        div[data-testid="stVerticalBlockBorderWrapper"],
        div[data-testid="stHorizontalBlock"],
        div[data-testid="stExpander"],
        div[data-testid="stSegmentedControl"],
        div[data-testid="stTextInput"] {
            max-width: 1100px;
            margin-left: auto;
            margin-right: auto;
        }

        [data-testid="stExpander"] {
            border-radius: 8px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="faq-intro">
        <div class="faq-kicker">Panduan aplikasi</div>
        <h1>Pertanyaan yang sering ditanyakan</h1>
        <div class="faq-description">
            Informasi edukatif tentang tanah longsor, variabel dampak, istilah
            analisis, dan penggunaan sistem clustering.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.container(border=True):
    manual_description, manual_action = st.columns(
        [3, 1],
        vertical_alignment="center",
    )
    with manual_description:
        st.subheader("Manual program")
    with manual_action:
        if MANUAL_PATH.is_file():
            st.download_button(
                "Unduh manual",
                data=MANUAL_PATH.read_bytes(),
                file_name="Manual_Book.pdf",
                mime="application/pdf",
                type="primary",
                width="stretch",
                icon=":material/download:",
            )
        else:
            st.error("File manual program tidak ditemukan.")

categories = [
    "Semua topik",
    "Tentang penelitian",
    "Edukasi tanah longsor",
    "Variabel dan istilah data",
    "Metode analisis",
    "Penggunaan aplikasi",
]
selected_category = st.segmented_control(
    "Pilih topik FAQ",
    options=categories,
    default="Semua topik",
    label_visibility="collapsed",
)
search_query = st.text_input(
    "Cari pertanyaan",
    placeholder="Contoh: K-Medoids, data, hasil clustering",
    icon=":material/search:",
)

visible_items = [
    item
    for item in FAQ_ITEMS
    if (
        selected_category == "Semua topik"
        or item["category"] == selected_category
    )
    and (
        not search_query
        or search_query.casefold() in item["question"].casefold()
        or search_query.casefold() in item["answer"].casefold()
        or search_query.casefold() in item["category"].casefold()
    )
]

st.caption(f"{len(visible_items)} pertanyaan")

if not visible_items:
    st.info("Tidak ada pertanyaan yang cocok. Coba kata kunci lain.")
else:
    previous_category = None
    for item in visible_items:
        if selected_category == "Semua topik" and item["category"] != previous_category:
            st.subheader(item["category"])
            previous_category = item["category"]

        with st.expander(item["question"]):
            st.write(item["answer"])

st.markdown(
    """
    <div style="
        border-top: 1px solid rgba(128, 128, 128, 0.2);
        color: rgba(128, 128, 128, 0.85);
        font-size: 13px;
        line-height: 1.8;
        margin-top: 36px;
        padding-top: 18px;
        text-align: center;
    ">
        © 2026 Alvin Kurniawan<br>
        Teknik Informatika · Universitas Tarumanagara
    </div>
    """,
    unsafe_allow_html=True,
)