# Basis pengetahuan contoh untuk prototype akademik Android.
# Aturan perlu divalidasi dan disesuaikan dengan referensi teknisi sebelum penggunaan nyata.

SYMPTOMS = {
    "A01": {"label": "Baterai cepat berkurang", "group": "Baterai dan suhu"},
    "A02": {"label": "Perangkat cepat panas saat penggunaan ringan", "group": "Baterai dan suhu"},
    "A03": {"label": "Persentase baterai meloncat atau tidak stabil", "group": "Baterai dan suhu"},
    "A04": {"label": "Perangkat mati atau restart sendiri", "group": "Baterai dan suhu"},
    "A05": {"label": "Layar menyala tetapi gambar tidak tampil dengan normal", "group": "Layar dan sentuhan"},
    "A06": {"label": "Muncul garis, bayangan, atau kedipan pada layar", "group": "Layar dan sentuhan"},
    "A07": {"label": "Layar tidak merespons sentuhan pada sebagian area", "group": "Layar dan sentuhan"},
    "A08": {"label": "Perangkat tidak mengisi daya", "group": "Pengisian daya"},
    "A09": {"label": "Pengisian daya tersambung dan terputus berulang", "group": "Pengisian daya"},
    "A10": {"label": "Konektor kabel terasa longgar atau harus diatur posisinya", "group": "Pengisian daya"},
    "A11": {"label": "Speaker tidak mengeluarkan suara", "group": "Audio"},
    "A12": {"label": "Suara speaker pecah atau sangat kecil", "group": "Audio"},
    "A13": {"label": "Mikrofon tidak menangkap suara saat panggilan atau rekaman", "group": "Audio"},
    "A14": {"label": "Wi-Fi tidak dapat diaktifkan atau sering terputus", "group": "Koneksi"},
    "A15": {"label": "Bluetooth tidak menemukan perangkat di sekitar", "group": "Koneksi"},
    "A16": {"label": "Aplikasi sering berhenti atau menutup sendiri", "group": "Sistem dan aplikasi"},
    "A17": {"label": "Perangkat lambat atau sering macet", "group": "Sistem dan aplikasi"},
    "A18": {"label": "Penyimpanan internal hampir penuh", "group": "Sistem dan aplikasi"},
    "A19": {"label": "Kamera menampilkan layar hitam atau gagal dibuka", "group": "Kamera"},
    "A20": {"label": "Hasil kamera buram meskipun lensa sudah dibersihkan", "group": "Kamera"},
}

DIAGNOSIS_INFO = {
    "D01": {"name": "Dugaan masalah baterai atau pengelolaan daya", "description": "Kombinasi gejala mengarah pada kemungkinan penurunan kondisi baterai atau gangguan pengelolaan daya.", "advice": "Periksa penggunaan baterai pada pengaturan Android. Jika perangkat menggembung, sangat panas, atau mati berulang, hentikan penggunaan dan minta bantuan teknisi."},
    "D02": {"name": "Dugaan masalah layar atau digitizer", "description": "Gejala mengarah pada kemungkinan gangguan panel layar, konektor layar, atau bagian sensor sentuh.", "advice": "Mulai ulang perangkat bila masih memungkinkan. Hindari menekan layar dan minta teknisi memeriksa panel serta konektornya."},
    "D03": {"name": "Dugaan masalah jalur pengisian daya", "description": "Gejala dapat berkaitan dengan kabel, adaptor, port USB, atau rangkaian pengisian daya.", "advice": "Uji dengan kabel dan adaptor yang sesuai serta tepercaya. Jangan mengorek port dengan benda logam; minta pemeriksaan teknisi."},
    "D04": {"name": "Dugaan masalah speaker atau mikrofon", "description": "Gejala mengarah pada kemungkinan gangguan speaker, mikrofon, pengaturan audio, atau jalur audio.", "advice": "Periksa volume, izin mikrofon, dan keluaran audio. Jika masalah terjadi di beberapa aplikasi, lakukan pemeriksaan teknisi."},
    "D05": {"name": "Dugaan masalah konektivitas nirkabel", "description": "Gejala dapat berkaitan dengan pengaturan jaringan, kompatibilitas, atau komponen Wi-Fi/Bluetooth.", "advice": "Mulai ulang perangkat dan periksa pengaturan koneksi. Jika tetap terjadi pada beberapa jaringan/perangkat, minta pemeriksaan teknisi."},
    "D06": {"name": "Dugaan masalah sistem, aplikasi, atau penyimpanan", "description": "Gejala dapat berkaitan dengan aplikasi bermasalah, sistem operasi, atau kapasitas penyimpanan yang terbatas.", "advice": "Periksa ruang penyimpanan, perbarui aplikasi dari toko resmi, dan cadangkan data penting sebelum reset atau pemulihan sistem."},
    "D07": {"name": "Dugaan masalah kamera", "description": "Gejala mengarah pada kemungkinan gangguan aplikasi kamera, modul kamera, fokus, atau konektornya.", "advice": "Uji kamera pada aplikasi lain dan bersihkan bagian luar lensa dengan kain lembut. Jika tetap gagal, minta teknisi memeriksa modul kamera."},
}

# IF–THEN: seluruh kondisi pada bagian IF harus terpenuhi.
RULES = [
    {"id": "R01", "if": ["A01", "A02"], "then": "D01"},
    {"id": "R02", "if": ["A01", "A03"], "then": "D01"},
    {"id": "R03", "if": ["A03", "A04"], "then": "D01"},
    {"id": "R04", "if": ["A05", "A06"], "then": "D02"},
    {"id": "R05", "if": ["A05", "A07"], "then": "D02"},
    {"id": "R06", "if": ["A08", "A09"], "then": "D03"},
    {"id": "R07", "if": ["A08", "A10"], "then": "D03"},
    {"id": "R08", "if": ["A11", "A12"], "then": "D04"},
    {"id": "R09", "if": ["A11", "A13"], "then": "D04"},
    {"id": "R10", "if": ["A14", "A15"], "then": "D05"},
    {"id": "R11", "if": ["A16", "A17"], "then": "D06"},
    {"id": "R12", "if": ["A16", "A18"], "then": "D06"},
    {"id": "R13", "if": ["A19", "A20"], "then": "D07"},
]
