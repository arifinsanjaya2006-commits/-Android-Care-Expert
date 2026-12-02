import streamlit as st
from knowledge_base.rules import SYMPTOMS, DIAGNOSIS_INFO, RULES
from engine.inference_engine import diagnose

st.set_page_config(page_title="Android Care Expert", page_icon="🤖", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1050px;}
.hero {padding: 28px; border-radius: 18px; background: linear-gradient(120deg,#123b32,#16856c); color: white;}
.result {padding:16px; border-radius:12px; background:#effaf6; border:1px solid #c9eadc;}
</style>
""", unsafe_allow_html=True)

if "page" not in st.session_state:
    st.session_state.page = "Beranda"

with st.sidebar:
    st.title("🤖 Android Care Expert")
    st.caption("Sistem Pakar Diagnosis Awal Android")
    page = st.radio("Navigasi", ["Beranda", "Konsultasi", "Tentang Metode"],
                    index=["Beranda", "Konsultasi", "Tentang Metode"].index(st.session_state.page))
    st.session_state.page = page
    st.divider()
    st.caption("Prototype edukatif — bukan pengganti pemeriksaan teknisi.")

if page == "Beranda":
    st.markdown('<div class="hero"><h1>Android Care Expert</h1><p>Sistem Pakar Diagnosis Awal Kerusakan Smartphone Android</p></div>', unsafe_allow_html=True)
    st.write("")
    st.subheader("Kenali kemungkinan masalah Android kamu")
    st.write("Pilih gejala yang dialami perangkat Android untuk mendapatkan dugaan awal kerusakan dan alasan aturan yang digunakan sistem.")
    c1, c2, c3 = st.columns(3)
    c1.metric("Metode", "Forward Chaining")
    c2.metric("Aturan", f"{len(RULES)}")
    c3.metric("Jenis dugaan", f"{len(DIAGNOSIS_INFO)}")
    st.info("Cara penggunaan: buka Konsultasi, pilih gejala yang sesuai, lalu tekan Proses Diagnosis.")
    st.warning("Hasil hanya berupa dugaan awal. Jenis dan penyebab masalah bisa berbeda tergantung merek, model, dan kondisi perangkat.")
    if st.button("Mulai Konsultasi", type="primary"):
        st.session_state.page = "Konsultasi"
        st.rerun()

elif page == "Konsultasi":
    st.title("Konsultasi Kerusakan Android")
    st.write("Pilih semua gejala yang kamu alami. Pilih berdasarkan kondisi perangkat, bukan perkiraan penyebabnya.")
    groups = {}
    for code, item in SYMPTOMS.items():
        groups.setdefault(item["group"], []).append((code, item["label"]))
    selected = []
    with st.form("android_diagnosis_form"):
        for group, items in groups.items():
            st.subheader(group)
            cols = st.columns(2)
            for i, (code, label) in enumerate(items):
                if cols[i % 2].checkbox(label, key=code):
                    selected.append(code)
        submitted = st.form_submit_button("🔎 Proses Diagnosis", type="primary", use_container_width=True)

    if submitted:
        if not selected:
            st.error("Pilih minimal satu gejala sebelum memproses diagnosis.")
        else:
            result = diagnose(selected)
            st.divider()
            st.subheader("Hasil Diagnosis")
            if result["diagnoses"]:
                for rank, diagnosis in enumerate(result["diagnoses"], start=1):
                    info = DIAGNOSIS_INFO[diagnosis["code"]]
                    st.markdown(f"### {rank}. {info['name']}")
                    st.markdown('<div class="result">', unsafe_allow_html=True)
                    st.write(info["description"])
                    st.write(f"**Aturan aktif:** {', '.join(diagnosis['rules'])}")
                    st.write(f"**Gejala pendukung:** {', '.join(SYMPTOMS[s]['label'] for s in diagnosis['matched'])}")
                    st.write(f"**Saran pemeriksaan awal:** {info['advice']}")
                    st.markdown('</div>', unsafe_allow_html=True)
                st.caption("Urutan hasil didasarkan pada jumlah aturan yang terpenuhi, bukan persentase kepastian.")
            else:
                st.warning("Belum ada aturan yang cocok dengan kombinasi gejala tersebut.")
                st.write("Coba periksa pilihan gejala. Jika masalah tetap terjadi, bawa perangkat ke teknisi.")
            with st.expander("Lihat fakta yang dimasukkan"):
                for code in selected:
                    st.write(f"- {SYMPTOMS[code]['label']}")
            with st.expander("Lihat proses penalaran"):
                st.write("Sistem menjadikan gejala terpilih sebagai fakta awal dan mencocokkannya dengan aturan IF–THEN.")
                if result["fired_rules"]:
                    for rule in result["fired_rules"]:
                        st.write(f"- **{rule['id']}**: Jika {', '.join(SYMPTOMS[s]['label'] for s in rule['if'])}, maka {DIAGNOSIS_INFO[rule['then']]['name']}.")
                else:
                    st.write("Tidak ada aturan yang seluruh kondisi IF-nya terpenuhi.")

elif page == "Tentang Metode":
    st.title("Tentang Sistem dan Metode")
    st.subheader("Metode Forward Chaining")
    st.write("Forward Chaining memulai penalaran dari fakta atau gejala yang dipilih pengguna. Mesin inferensi memeriksa aturan IF–THEN. Jika semua kondisi IF terpenuhi, aturan aktif dan menghasilkan kesimpulan pada bagian THEN.")
    st.subheader("Contoh aturan")
    st.code("IF perangkat cepat panas AND baterai cepat berkurang\\nTHEN dugaan masalah baterai atau konsumsi daya.", language="text")
    st.subheader("Batasan sistem")
    st.write("Aplikasi ini merupakan prototype akademik dengan aturan contoh. Gejala yang sama dapat disebabkan oleh beberapa hal. Diagnosis pasti memerlukan pemeriksaan langsung dan informasi model perangkat.")
    st.caption("Identitas pembuat: lengkapi nama dan NIM pada README.md.")
