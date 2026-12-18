import ipaddress
import streamlit as st
import streamlit.components.v1 as components

# -----------------------------------------------------------------------------
# KONFIGURASI HALAMAN
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Media Belajar Informatika XI - Komputer & Jaringan Internet",
    page_icon="🌐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------------------------------------------------------
# CUSTOM CSS (TEMA BIRU TEKNOLOGI / CYBER NETWORKING)
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #f4f8fc;
    }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0b192c 0%, #102a43 100%);
        color: #f0f4f8;
    }
    section[data-testid="stSidebar"] * {
        color: #f0f4f8 !important;
    }
    section[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label {
        background-color: rgba(255, 255, 255, 0.06);
        padding: 10px 14px;
        border-radius: 8px;
        margin-bottom: 6px;
        border: 1px solid rgba(56, 189, 248, 0.2);
        transition: all 0.2s ease;
    }
    section[data-testid="stSidebar"] .stRadio > div[role="radiogroup"] > label:hover {
        background-color: rgba(14, 165, 233, 0.25);
        border-color: #38bdf8;
    }

    .hero-box {
        background: linear-gradient(135deg, #0b192c 0%, #0369a1 60%, #0ea5e9 100%);
        color: white;
        padding: 2rem 2.2rem;
        border-radius: 16px;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px rgba(3, 105, 161, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.15);
    }
    .hero-box h1 {
        color: #ffffff !important;
        margin: 0 0 0.5rem 0;
        font-size: 2rem;
        font-weight: 800;
    }
    .hero-box p {
        color: #e0f2fe !important;
        margin: 0;
        font-size: 1.05rem;
        line-height: 1.6;
    }

    .cyber-card {
        background: #ffffff;
        padding: 1.4rem;
        border-radius: 12px;
        border-left: 5px solid #0284c7;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.06);
        margin-bottom: 1rem;
        height: 100%;
    }
    .cyber-card h3, .cyber-card h4 {
        color: #0c4a6e;
        margin-top: 0;
    }
    .step-badge {
        display: inline-block;
        background: #0284c7;
        color: white;
        font-weight: 700;
        font-size: 0.78rem;
        padding: 3px 10px;
        border-radius: 20px;
        margin-bottom: 6px;
    }

    .metric-box {
        background: #ffffff;
        border: 1px solid #bae6fd;
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
        box-shadow: 0 3px 10px rgba(2, 132, 199, 0.08);
        margin-bottom: 0.8rem;
    }
    .metric-label {
        font-size: 0.82rem;
        color: #475569;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .metric-value {
        font-size: 1.25rem;
        color: #0369a1;
        font-weight: 800;
        margin-top: 4px;
        font-family: 'Courier New', monospace;
    }

    .custom-footer {
        text-align: center;
        padding: 1.2rem;
        margin-top: 2.5rem;
        border-top: 1px solid #cbd5e1;
        color: #475569;
        font-size: 0.9rem;
        font-weight: 500;
    }
    .custom-footer strong {
        color: #0369a1;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# SIDEBAR NAVIGASI
# -----------------------------------------------------------------------------
with st.sidebar:
    st.markdown(
        """
        <div style="text-align:center; padding: 10px 0 18px 0;">
            <div style="font-size: 2.5rem;">🌐</div>
            <h2 style="margin: 0; font-size: 1.3rem; color: #38bdf8 !important;">NET-LEARN XI</h2>
            <p style="font-size: 0.82rem; opacity: 0.85; margin: 4px 0 0 0;">Informatika Kelas XI SMA</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("---")
    menu = st.radio(
        "Pilih Menu Pembelajaran:",
        [
            "🏠 Beranda & Peta Konsep",
            "📖 Materi Pelajaran Lengkap",
            "🎬 Simulasi & Animasi",
            "🧮 Kalkulator IP & Subnetting",
            "📝 Kuis Interaktif (10 Soal)",
        ],
    )
    st.markdown("---")
    st.markdown(
        """
        <div style="font-size:0.8rem; opacity:0.85; line-height:1.5;">
        <b>Cakupan Materi:</b><br>
        • Perangkat Komputer<br>
        • Jenis Jaringan (PAN/LAN/MAN/WAN)<br>
        • Topologi (Star, Bus, Ring, Mesh, Tree, Hybrid)<br>
        • Internet, Protokol & Keamanan<br>
        • Model OSI & TCP/IP<br>
        • IPv4 & Subnetting (CIDR)<br>
        </div>
        """,
        unsafe_allow_html=True,
    )

# -----------------------------------------------------------------------------
# MENU 1: BERANDA & PETA KONSEP
# -----------------------------------------------------------------------------
if menu == "🏠 Beranda & Peta Konsep":
    st.markdown(
        """
        <div class="hero-box">
            <h1>Komputer dan Jaringan Internet</h1>
            <p>Selamat datang di media pembelajaran interaktif <b>Informatika Kelas XI</b>.
            Di sini kamu dapat mempelajari materi lengkap mulai dari perangkat komputer, jenis-jenis jaringan,
            seluruh topologi jaringan, internet & protokol, hingga simulasi animasi perangkat komputer,
            pengiriman paket data, kalkulator IP/Subnetting, dan kuis evaluasi.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns([1.2, 1])

    with col1:
        st.markdown("### 🎯 Tujuan Pembelajaran")
        st.markdown(
            """
            <div class="cyber-card">
                <p>Setelah mempelajari dan mencoba simulasi pada aplikasi ini, peserta didik diharapkan mampu:</p>
                <ol style="line-height: 1.8;">
                    <li><b>Mengidentifikasi</b> komponen perangkat komputer (<i>hardware, software, brainware</i>) serta alur kerja antar perangkat.</li>
                    <li><b>Mengklasifikasikan</b> jenis-jenis jaringan komputer (PAN, LAN, CAN, MAN, WAN, VPN) serta perangkat & media transmisinya.</li>
                    <li><b>Membandingkan</b> karakteristik, kelebihan, kekurangan, dan studi kasus seluruh topologi jaringan (<b>Star, Bus, Ring, Mesh, Tree, Hybrid</b>).</li>
                    <li><b>Memahami</b> cara kerja internet, model OSI & TCP/IP, protokol dasar, serta etika keamanan digital.</li>
                    <li><b>Menghitung</b> Subnet Mask, Network ID, Broadcast ID, dan rentang IP Host yang valid dari notasi CIDR/Prefix.</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown("### 🗺️ Ringkasan Alur Belajar")
        st.markdown(
            """
            <div class="cyber-card">
                <span class="step-badge">LANGKAH 1</span> <b>Baca Materi Lengkap</b><br>
                <small>Pelajari 5 tab materi inti di menu <i>Materi Pelajaran Lengkap</i>.</small><br><br>
                <span class="step-badge">LANGKAH 2</span> <b>Simulasi & Animasi</b><br>
                <small>Coba animasi perangkat komputer, alur paket data & diagram animasi topologi.</small><br><br>
                <span class="step-badge">LANGKAH 3</span> <b>Praktik IP & Subnetting</b><br>
                <small>Gunakan kalkulator interaktif untuk membedah alamat IPv4 & CIDR.</small><br><br>
                <span class="step-badge">LANGKAH 4</span> <b>Evaluasi Kuis</b><br>
                <small>Uji pemahaman dengan 10 soal pilihan ganda lengkap dengan pembahasan.</small>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### 📚 Peta Konsep Interaktif")
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        ("💻", "Perangkat Komputer", "Interaksi Hardware (Input, Proses, Output, Storage), Software (OS & Aplikasi), dan Brainware."),
        ("🔗", "Jenis Jaringan", "Cakupan PAN, LAN, CAN, MAN, WAN, hingga WLAN/VPN beserta media kabel & nirkabel."),
        ("🕸️", "Topologi Jaringan", "Struktur koneksi Star, Bus, Ring, Mesh, Tree, dan Hybrid dengan analisis kelebihan & kekurangan."),
        ("🌍", "Internet & IPv4", "Model OSI/TCP-IP, protokol HTTP/HTTPS/DNS, keamanan digital, serta pengalamatan CIDR."),
    ]
    for col, (icon, title, desc) in zip([c1, c2, c3, c4], cards):
        with col:
            st.markdown(
                f"""
                <div class="cyber-card" style="text-align:center;">
                    <div style="font-size:2rem; margin-bottom:6px;">{icon}</div>
                    <h4 style="margin-bottom:6px;">{title}</h4>
                    <p style="font-size:0.88rem; color:#475569; margin:0;">{desc}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# -----------------------------------------------------------------------------
# MENU 2: MATERI PELAJARAN LENGKAP (5 TAB)
# -----------------------------------------------------------------------------
elif menu == "📖 Materi Pelajaran Lengkap":
    st.markdown(
        """
        <div class="hero-box" style="padding:1.4rem 1.8rem;">
            <h1 style="font-size:1.6rem;">📖 Materi Pelajaran Informatika XI (Lengkap)</h1>
            <p>Pelajari setiap bagian secara berurutan mulai dari <b>Perangkat Komputer</b>, <b>Jenis Jaringan</b>, <b>Topologi</b>, <b>Internet</b>, hingga <b>Model OSI & TCP/IP</b>.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_m1, tab_m2, tab_m3, tab_m4, tab_m5 = st.tabs([
        "💻 1. Perangkat Komputer",
        "🔗 2. Jenis Jaringan & Media",
        "🕸️ 3. Topologi Jaringan",
        "🌍 4. Internet & Keamanan",
        "📚 5. Model OSI & TCP/IP",
    ])

    with tab_m1:
        st.markdown("### Sistem Komputer: 3 Pilar Utama")
        st.markdown(
            """
            <div class="cyber-card">
                <p>Sebuah sistem komputer hanya dapat bekerja secara optimal apabila tiga komponen utamanya saling berinteraksi:</p>
                <ol style="line-height: 1.8;">
                    <li><b>Hardware (Perangkat Keras):</b> Komponen fisik komputer yang dapat dilihat, disentuh, dan dirangkai secara elektronik.</li>
                    <li><b>Software (Perangkat Lunak):</b> Sekumpulan instruksi atau program digital yang mengatur kerja hardware.</li>
                    <li><b>Brainware (Pengguna):</b> Manusia yang mengoperasikan, merancang, memelihara, atau mengelola sistem komputer (contoh: <i>user, programmer, administrator jaringan, teknisi IT</i>).</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Pengelompokan Hardware Berdasarkan Fungsinya")
        h1, h2 = st.columns(2)
        with h1:
            st.markdown(
                """
                <div class="cyber-card">
                    <h4>📥 Input Device (Perangkat Masukan)</h4>
                    <p>Alat untuk memasukkan data, teks, suara, gambar, atau perintah ke dalam komputer.<br>
                    <b>Contoh:</b> Keyboard, Mouse, Touchpad, Scanner, Barcode Reader, Microphone, Webcam.</p>
                    <hr style="border-color:#e2e8f0;">
                    <h4>⚙️ Process Device (Perangkat Pemrosesan)</h4>
                    <p>Pusat pengolahan data, instruksi, dan perhitungan logika.<br>
                    <b>Contoh:</b> CPU (Processor), Motherboard, GPU (VGA Card), RAM (memori kerja sementara/<i>volatile</i>), Power Supply (PSU).</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with h2:
            st.markdown(
                """
                <div class="cyber-card">
                    <h4>📤 Output Device (Perangkat Keluaran)</h4>
                    <p>Alat untuk menampilkan atau mengeluarkan hasil pengolahan data kepada pengguna.<br>
                    <b>Contoh:</b> Monitor, Printer, Speaker, Headset, Proyektor, Plotter.</p>
                    <hr style="border-color:#e2e8f0;">
                    <h4>💾 Storage Device (Perangkat Penyimpanan)</h4>
                    <p>Media penyimpanan data secara permanen (<i>non-volatile</i>).<br>
                    <b>Contoh:</b> SSD NVMe/SATA (sangat cepat), HDD (kapasitas besar), Flashdisk, Memory Card, Optical Disc.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with st.expander("🧩 Jenis-Jenis Software (Perangkat Lunak) & Contohnya"):
            st.markdown(
                """
                * **Sistem Operasi (OS):** Mengelola seluruh sumber daya hardware dan menyediakan antarmuka bagi pengguna (contoh: Windows 11, Linux Ubuntu, macOS, Android, iOS).
                * **Perangkat Lunak Aplikasi:** Program untuk membantu pekerjaan spesifik pengguna (contoh: Microsoft Office, Google Chrome, VS Code, Adobe Photoshop, Cisco Packet Tracer).
                * **Bahasa Pemrograman & Compiler:** Alat untuk menulis dan menerjemahkan program (contoh: Python, PHP, JavaScript, C++).
                * **Perangkat Lunak Utilitas:** Program untuk pemeliharaan, keamanan, dan optimasi sistem (contoh: Antivirus, Disk Cleanup, Backup Tool, Driver).
                """
            )

        st.info("💡 **Tips:** Buka menu **🎬 Simulasi & Animasi → 🖥️ Animasi Perangkat Komputer** untuk melihat alur kerja bergerak dari Input → CPU/RAM → Storage → Output!")

    with tab_m2:
        st.markdown("### Pengertian & Manfaat Jaringan Komputer")
        st.markdown(
            """
            <div class="cyber-card">
                <p><b>Jaringan Komputer</b> adalah sekumpulan dua atau lebih perangkat komputer yang saling terhubung melalui media transmisi (kabel maupun nirkabel/WiFi) untuk <b>berbagi data, informasi, dan sumber daya</b> (seperti printer, file server, atau koneksi internet).</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### 1. Jenis Jaringan Berdasarkan Cakupan Wilayah")
        st.table(
            {
                "Jenis Jaringan": [
                    "PAN (Personal Area Network)",
                    "LAN (Local Area Network)",
                    "CAN (Campus Area Network)",
                    "MAN (Metropolitan Area Network)",
                    "WAN (Wide Area Network)",
                ],
                "Jangkauan": [
                    "~1–10 meter (pribadi)",
                    "Satu ruangan / gedung / sekolah",
                    "Beberapa gedung dalam 1 kawasan/kampus",
                    "Satu kota / wilayah metropolitan",
                    "Antar kota, negara, hingga benua",
                ],
                "Contoh Nyata": [
                    "Bluetooth HP ke headset/laptop, tethering USB",
                    "Jaringan laboratorium komputer & kantor",
                    "Koneksi antar gedung fakultas/sekolah",
                    "Koneksi antar kantor cabang bank dalam 1 kota",
                    "Jaringan internet global & backbone ISP",
                ],
            }
        )

        st.markdown("### 2. Jenis Jaringan Berdasarkan Media Transmisi & Arsitektur")
        j1, j2 = st.columns(2)
        with j1:
            st.markdown(
                """
                <div class="cyber-card">
                    <h4>🔌 Berdasarkan Media Transmisi</h4>
                    <ul>
                        <li><b>Wired Network (Kabel):</b> Menggunakan kabel UTP/STP (RJ-45), Coaxial, atau Fiber Optik. Lebih stabil, cepat, dan minim gangguan sinyal.</li>
                        <li><b>Wireless Network (WLAN/Nirkabel):</b> Menggunakan gelombang radio (WiFi, Bluetooth, 4G/5G, Satelit). Fleksibel dan mudah untuk perangkat bergerak.</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with j2:
            st.markdown(
                """
                <div class="cyber-card">
                    <h4>🏗️ Berdasarkan Peran & Akses</h4>
                    <ul>
                        <li><b>Client-Server:</b> Ada komputer khusus (<i>server</i>) yang melayani permintaan data dari komputer pengguna (<i>client</i>).</li>
                        <li><b>Peer-to-Peer (P2P):</b> Semua komputer memiliki kedudukan setara, bisa saling mengirim dan menerima file tanpa server pusat.</li>
                        <li><b>VPN (Virtual Private Network):</b> Jaringan privat terenkripsi yang berjalan di atas jaringan publik (internet) agar akses lebih aman.</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown("### 3. Perangkat Keras Utama dalam Jaringan")
        p1, p2, p3, p4 = st.columns(4)
        devs = [
            ("🔌", "NIC / LAN Card", "Kartu jaringan (kabel/WiFi) yang memiliki alamat fisik unik (<b>MAC Address</b>) pada setiap perangkat."),
            ("🔀", "Switch", "Menghubungkan banyak perangkat dalam satu LAN dan meneruskan data berdasarkan <b>MAC Address</b> (Layer 2)."),
            ("🛜", "Router", "Menghubungkan dua atau lebih jaringan berbeda dan memilih jalur terbaik berdasarkan <b>IP Address</b> (Layer 3)."),
            ("📡", "Access Point & Modem", "<b>AP</b> memancarkan sinyal WiFi; <b>Modem</b> mengubah sinyal ISP (fiber/telepon) menjadi data digital jaringan."),
        ]
        for col, (icon, name, desc) in zip([p1, p2, p3, p4], devs):
            with col:
                st.markdown(
                    f"""
                    <div class="cyber-card" style="text-align:center;">
                        <div style="font-size:1.8rem;">{icon}</div>
                        <h4 style="margin:6px 0;">{name}</h4>
                        <p style="font-size:0.84rem; margin:0;">{desc}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    with tab_m3:
        st.markdown("### Mengenal Topologi Jaringan Komputer")
        st.markdown(
            """
            <div class="cyber-card">
                <p><b>Topologi Jaringan</b> adalah pola atau tata letak fisik maupun logis bagaimana perangkat-perangkat (<i>node</i>) saling dihubungkan dalam sebuah jaringan komputer. Pemilihan topologi mempengaruhi <b>biaya, kecepatan, kemudahan perawatan, dan ketahanan jaringan</b>.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Tabel Perbandingan 6 Topologi Jaringan")
        st.table(
            {
                "Topologi": ["Star (Bintang)", "Bus (Garis Lurus)", "Ring (Cincin)", "Mesh (Penuh)", "Tree (Pohon)", "Hybrid (Gabungan)"],
                "Ciri Utama": [
                    "Semua PC terhubung ke 1 perangkat pusat (Switch/Hub)",
                    "Semua PC menempel pada 1 kabel utama (backbone) berujung terminator",
                    "PC terhubung melingkar membentuk cincin, data mengalir searah",
                    "Setiap perangkat saling terhubung langsung satu sama lain",
                    "Gabungan Star bertingkat yang terhubung ke backbone (hirarki)",
                    "Kombinasi 2 atau lebih topologi berbeda dalam 1 jaringan besar",
                ],
                "Kelebihan Utama": [
                    "Mudah dirawat & ditambah; 1 kabel putus tidak mematikan jaringan",
                    "Hemat kabel & biaya awal paling murah",
                    "Minim tabrakan data (collision) karena aliran searah",
                    "Keandalan sangat tinggi (banyak jalur cadangan/redundansi)",
                    "Mudah dikelola per lantai/divisi pada gedung besar",
                    "Sangat fleksibel menyesuaikan kebutuhan setiap ruangan",
                ],
                "Kekurangan Utama": [
                    "Jika Switch pusat rusak, seluruh jaringan lumpuh",
                    "Jika kabel backbone putus, seluruh jaringan mati",
                    "Jika 1 titik/kabel putus, cincin terganggu (tanpa dual-ring)",
                    "Biaya sangat mahal & konfigurasi kabel sangat rumit",
                    "Jika node/backbone tingkat atas putus, cabang di bawahnya terputus",
                    "Perancangan, biaya, dan pemeliharaan lebih kompleks",
                ],
                "Contoh Penggunaan": [
                    "Lab komputer sekolah, kantor modern, WiFi rumah",
                    "Jaringan komputer generasi lama / skala sangat kecil",
                    "Backbone fiber optik antar gedung (FDDI/SONET)",
                    "Backbone ISP, perbankan kritis, militer",
                    "Jaringan sekolah/kampus bertingkat banyak lantai",
                    "Perusahaan besar & jaringan multi-cabang",
                ],
            }
        )

        st.info("💡 **Tips:** Buka menu **🎬 Simulasi & Animasi** di sebelah kiri untuk melihat **diagram animasi bergerak** dari topologi *Star, Bus, Ring,* dan *Mesh* secara interaktif.")

    with tab_m4:
        st.markdown("### Apa Itu Internet?")
        st.markdown(
            """
            <div class="cyber-card">
                <p><b>Internet</b> (<i>Interconnected Network</i>) adalah jaringan komputer berskala global yang menghubungkan miliaran perangkat di seluruh dunia menggunakan standar protokol komunikasi bersama, yaitu <b>TCP/IP</b>.</p>
                <p style="margin-bottom:0;">Ketika kamu membuka sebuah website, permintaan dari browser dikirim melalui <b>Router → ISP (penyedia internet) → DNS Server → Server Website</b>, lalu halaman dikirim kembali ke layarmu dalam hitungan milidetik.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Protokol Penting di Internet")
        i1, i2 = st.columns(2)
        with i1:
            st.markdown(
                """
                <div class="cyber-card">
                    <ul style="line-height: 1.9;">
                        <li><b>TCP/IP:</b> Protokol utama untuk memecah data menjadi paket, memberi alamat, dan mengirimkannya hingga sampai tujuan secara utuh.</li>
                        <li><b>HTTP / HTTPS:</b> Protokol untuk membuka halaman website di browser. <b>HTTPS</b> dilengkapi enkripsi SSL/TLS sehingga jauh lebih aman.</li>
                        <li><b>DNS (Domain Name System):</b> Buku telepon internet yang menerjemahkan nama domain (mis. <code>google.com</code>) menjadi alamat IP.</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with i2:
            st.markdown(
                """
                <div class="cyber-card">
                    <ul style="line-height: 1.9;">
                        <li><b>DHCP:</b> Memberikan alamat IP, Subnet Mask, dan Gateway secara otomatis kepada perangkat yang baru terhubung ke jaringan.</li>
                        <li><b>FTP / SFTP:</b> Protokol untuk mengunggah dan mengunduh (transfer) file antar komputer/server.</li>
                        <li><b>SMTP / IMAP / POP3:</b> Protokol untuk mengirim dan menerima surat elektronik (email).</li>
                    </ul>
                </div>
                """,
                unsafe_allow_html=True,
            )

        with st.expander("🛡️ Keamanan Siber & Etika Digital (Wajib Diketahui)"):
            st.markdown(
                """
                1. **Gunakan Password Kuat & 2FA:** Kombinasikan huruf besar, kecil, angka, dan simbol; aktifkan verifikasi dua langkah pada akun penting.
                2. **Waspadai Phishing & Malware:** Jangan mengklik tautan mencurigakan yang meminta data login, PIN, atau kode OTP.
                3. **Cek Ikon Gembok (HTTPS):** Pastikan alamat situs diawali `https://` sebelum memasukkan data pribadi atau transaksi.
                4. **Gunakan Jaringan WiFi Publik dengan Hati-hati:** Hindari login perbankan di WiFi publik tanpa proteksi/VPN.
                5. **Jaga Jejak Digital:** Pikirkan dampak sebelum membagikan informasi pribadi, foto, atau komentar di ruang publik digital.
                """
            )

    with tab_m5:
        st.markdown("### Perbandingan Model Referensi OSI (7 Layer) & TCP/IP (4 Layer)")
        st.markdown(
            """
            <div class="cyber-card">
                <p>Agar perangkat dari merek dan sistem operasi yang berbeda dapat saling berkomunikasi di jaringan, digunakan standar lapisan (<i>layer</i>). <b>Model OSI</b> digunakan sebagai panduan teori & pemecahan masalah, sedangkan <b>TCP/IP</b> adalah standar praktis yang digunakan internet saat ini.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.table(
            {
                "No": ["7", "6", "5", "4", "3", "2", "1"],
                "Model OSI (7 Layer)": [
                    "Application",
                    "Presentation",
                    "Session",
                    "Transport",
                    "Network",
                    "Data Link",
                    "Physical",
                ],
                "Padanan TCP/IP": [
                    "Application",
                    "Application",
                    "Application",
                    "Transport",
                    "Internet",
                    "Network Access",
                    "Network Access",
                ],
                "Fungsi Utama": [
                    "Antarmuka langsung dengan aplikasi pengguna (Browser, Email)",
                    "Enkripsi, dekripsi, kompresi, dan format data (JPEG, MP4, SSL)",
                    "Mengatur pembukaan, pemeliharaan, dan penutupan sesi komunikasi",
                    "Pemecahan data (segment), reliabilitas & port (TCP/UDP)",
                    "Pengalamatan logis (IP Address) dan penentuan jalur (Routing)",
                    "Pengalamatan fisik (MAC Address), frame, dan deteksi error di LAN",
                    "Transmisi bit mentah (0 dan 1) lewat kabel, cahaya, atau gelombang radio",
                ],
                "Contoh / Perangkat": [
                    "HTTP, HTTPS, DNS, FTP",
                    "TLS/SSL, JSON, MPEG",
                    "NetBIOS, RPC",
                    "TCP (akurat), UDP (cepat)",
                    "IPv4, IPv6, Router",
                    "Switch, Ethernet, WiFi",
                    "Kabel UTP, Fiber Optik, Hub",
                ],
            }
        )

# -----------------------------------------------------------------------------
# MENU 3: SIMULASI & ANIMASI INTERAKTIF
# -----------------------------------------------------------------------------
elif menu == "🎬 Simulasi & Animasi":
    st.markdown(
        """
        <div class="hero-box" style="padding:1.4rem 1.8rem;">
            <h1 style="font-size:1.6rem;">🎬 Simulasi & Animasi Interaktif</h1>
            <p>Eksplorasi cara kerja <b>perangkat komputer</b>, pergerakan <b>paket data jaringan</b>, dan diagram animasi <b>topologi jaringan</b>.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab0, tab1, tab2 = st.tabs([
        "🖥️ Animasi Perangkat Komputer",
        "📦 Animasi Pengiriman Paket Data",
        "🕸️ Visualisasi Topologi Jaringan",
    ])

    # --- TAB 0: ANIMASI PERANGKAT KOMPUTER ---
    with tab0:
        st.markdown("Klik tombol **▶ Jalankan Alur Kerja** untuk melihat bagaimana data mengalir dari **Input** hingga tampil di **Output**, atau klik langsung salah satu perangkat untuk melihat fungsinya.")

        hardware_html = """
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            * { box-sizing: border-box; font-family: 'Segoe UI', Tahoma, sans-serif; }
            body { margin: 0; padding: 8px; background: transparent; }
            .stage {
                background: linear-gradient(135deg, #0b192c 0%, #0f2942 100%);
                border-radius: 14px;
                padding: 20px;
                color: white;
                box-shadow: 0 8px 20px rgba(11, 25, 44, 0.25);
                border: 1px solid #1e3a5f;
            }
            .controls {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 10px;
                margin-bottom: 18px;
            }
            .btn {
                background: linear-gradient(90deg, #0284c7, #38bdf8);
                color: #0b192c;
                border: none;
                padding: 9px 18px;
                border-radius: 8px;
                font-weight: 800;
                font-size: 13px;
                cursor: pointer;
                transition: transform 0.15s;
            }
            .btn:hover { transform: translateY(-2px); box-shadow: 0 4px 14px rgba(56, 189, 248, 0.5); }
            .btn-reset {
                background: rgba(255,255,255,0.12);
                color: #e2e8f0;
                border: 1px solid rgba(255,255,255,0.25);
                padding: 9px 14px;
                border-radius: 8px;
                font-weight: 600;
                cursor: pointer;
                font-size: 13px;
            }
            .flow-row {
                display: flex;
                justify-content: space-between;
                align-items: center;
                gap: 8px;
                margin: 12px 0 18px 0;
                flex-wrap: nowrap;
            }
            .hw-node {
                flex: 1;
                background: #132a46;
                border: 2px solid #1e4976;
                border-radius: 12px;
                padding: 14px 8px;
                text-align: center;
                cursor: pointer;
                transition: all 0.3s ease;
                position: relative;
            }
            .hw-node:hover {
                border-color: #38bdf8;
                transform: translateY(-3px);
            }
            .hw-node.active {
                border-color: #22c55e;
                background: rgba(34, 197, 94, 0.18);
                box-shadow: 0 0 20px rgba(34, 197, 94, 0.55);
                transform: scale(1.06);
            }
            .hw-node .icon {
                font-size: 32px;
                display: inline-block;
                transition: transform 0.3s;
            }
            .hw-node.active .icon {
                animation: bounce 0.6s ease infinite alternate;
            }
            @keyframes bounce {
                from { transform: translateY(0); }
                to { transform: translateY(-5px); }
            }
            .hw-node .title { font-weight: 800; font-size: 13px; margin-top: 6px; color: #f8fafc; }
            .hw-node .role { font-size: 11px; color: #7dd3fc; margin-top: 2px; }
            .arrow {
                color: #334155;
                font-size: 22px;
                font-weight: bold;
                transition: all 0.3s;
                user-select: none;
            }
            .arrow.active {
                color: #38bdf8;
                text-shadow: 0 0 10px #38bdf8;
                transform: scale(1.25);
            }
            .detail-panel {
                background: rgba(255, 255, 255, 0.06);
                border: 1px solid rgba(56, 189, 248, 0.3);
                border-left: 4px solid #38bdf8;
                border-radius: 10px;
                padding: 14px 16px;
                min-height: 82px;
            }
            .detail-panel h4 { margin: 0 0 6px 0; color: #38bdf8; font-size: 15px; }
            .detail-panel p { margin: 0; font-size: 13px; color: #e2e8f0; line-height: 1.5; }
            .badge {
                display: inline-block;
                background: #0284c7;
                color: white;
                font-size: 10px;
                font-weight: 700;
                padding: 2px 8px;
                border-radius: 12px;
                margin-left: 6px;
            }
        </style>
        </head>
        <body>
        <div class="stage">
            <div class="controls">
                <div>
                    <strong style="font-size:16px; color:#38bdf8;">Alur Kerja Perangkat Komputer (IPOS Cycle)</strong>
                    <div style="font-size:12px; color:#bae6fd;">Input → Process (CPU & RAM) → Storage → Output</div>
                </div>
                <div style="display:flex; gap:8px;">
                    <button class="btn" onclick="playCycle()">▶ Jalankan Alur Kerja</button>
                    <button class="btn-reset" onclick="resetCycle()">↺ Reset</button>
                </div>
            </div>

            <div class="flow-row">
                <div class="hw-node" id="hw0" onclick="selectHW(0)">
                    <div class="icon">⌨️</div>
                    <div class="title">Keyboard & Mouse</div>
                    <div class="role">INPUT DEVICE</div>
                </div>
                <div class="arrow" id="arr0">➜</div>
                <div class="hw-node" id="hw1" onclick="selectHW(1)">
                    <div class="icon">🧠</div>
                    <div class="title">CPU (Processor)</div>
                    <div class="role">PROCESS DEVICE</div>
                </div>
                <div class="arrow" id="arr1">➜</div>
                <div class="hw-node" id="hw2" onclick="selectHW(2)">
                    <div class="icon">⚡</div>
                    <div class="title">RAM</div>
                    <div class="role">MEMORI SEMENTARA</div>
                </div>
                <div class="arrow" id="arr2">➜</div>
                <div class="hw-node" id="hw3" onclick="selectHW(3)">
                    <div class="icon">💾</div>
                    <div class="title">SSD / HDD</div>
                    <div class="role">STORAGE DEVICE</div>
                </div>
                <div class="arrow" id="arr3">➜</div>
                <div class="hw-node" id="hw4" onclick="selectHW(4)">
                    <div class="icon">🖥️</div>
                    <div class="title">Monitor / Printer</div>
                    <div class="role">OUTPUT DEVICE</div>
                </div>
            </div>

            <div class="detail-panel" id="detailPanel">
                <h4>Pilih Perangkat atau Jalankan Animasi</h4>
                <p>Klik salah satu kotak perangkat di atas untuk mempelajari fungsinya, atau tekan tombol <b>"▶ Jalankan Alur Kerja"</b> untuk melihat animasi pemrosesan data secara otomatis.</p>
            </div>
        </div>

        <script>
            const info = [
                {
                    title: "1. Input Device — Keyboard & Mouse",
                    badge: "MASUKAN",
                    desc: "Menangkap aksi pengguna (mengetik huruf, mengklik tombol, menggeser kursor) lalu mengubahnya menjadi sinyal digital (kode biner 0 & 1) untuk dikirim ke CPU."
                },
                {
                    title: "2. Process Device — CPU (Central Processing Unit)",
                    badge: "OTAK KOMPUTER",
                    desc: "Membaca instruksi dan mengolah seluruh perhitungan logika serta aritmatika (ALU). CPU mengatur aliran data antara RAM, Storage, dan perangkat Output."
                },
                {
                    title: "3. Memori Kerja — RAM (Random Access Memory)",
                    badge: "VOLATILE",
                    desc: "Menyimpan data dan program yang sedang aktif digunakan agar dapat diakses CPU dengan sangat cepat. Data di RAM akan hilang saat komputer dimatikan."
                },
                {
                    title: "4. Storage Device — SSD / HDD",
                    badge: "NON-VOLATILE",
                    desc: "Menyimpan sistem operasi, aplikasi, dan file secara permanen. SSD jauh lebih cepat dibanding HDD karena tidak memakai piringan mekanik."
                },
                {
                    title: "5. Output Device — Monitor & Printer",
                    badge: "KELUARAN",
                    desc: "Menampilkan hasil pengolahan data agar mudah dipahami manusia—baik dalam bentuk visual di layar monitor, suara di speaker, maupun cetak kertas di printer."
                }
            ];

            let timers = [];
            function clearTimers() {
                timers.forEach(t => clearTimeout(t));
                timers = [];
            }

            function resetCycle() {
                clearTimers();
                for (let i = 0; i < 5; i++) {
                    document.getElementById('hw' + i).classList.remove('active');
                }
                for (let i = 0; i < 4; i++) {
                    document.getElementById('arr' + i).classList.remove('active');
                }
                document.getElementById('detailPanel').innerHTML =
                    '<h4>Pilih Perangkat atau Jalankan Animasi</h4>' +
                    '<p>Klik salah satu kotak perangkat di atas untuk mempelajari fungsinya, atau tekan tombol <b>"▶ Jalankan Alur Kerja"</b> untuk melihat animasi pemrosesan data secara otomatis.</p>';
            }

            function selectHW(idx) {
                clearTimers();
                for (let i = 0; i < 5; i++) {
                    document.getElementById('hw' + i).classList.toggle('active', i === idx);
                }
                for (let i = 0; i < 4; i++) {
                    document.getElementById('arr' + i).classList.toggle('active', i < idx);
                }
                const d = info[idx];
                document.getElementById('detailPanel').innerHTML =
                    `<h4>${d.title} <span class="badge">${d.badge}</span></h4><p>${d.desc}</p>`;
            }

            function playCycle() {
                resetCycle();
                for (let i = 0; i < 5; i++) {
                    timers.push(setTimeout(() => {
                        selectHW(i);
                    }, i * 1900));
                }
            }
        </script>
        </body>
        </html>
        """
        components.html(hardware_html, height=315, scrolling=False)

    # --- TAB 1: ANIMASI PAKET DATA ---
    with tab1:
        st.markdown("Klik tombol **Kirim Paket** di bawah untuk melihat bagaimana data bergerak dari **Sender** menuju **Router** hingga diterima **Receiver**.")

        packet_html = """
        <!DOCTYPE html>
        <html>
        <head>
        <style>
            * { box-sizing: border-box; font-family: 'Segoe UI', Tahoma, sans-serif; }
            body { margin: 0; padding: 10px; background: transparent; }
            .stage {
                background: linear-gradient(135deg, #0b192c 0%, #0f2942 100%);
                border-radius: 14px;
                padding: 24px 20px;
                color: white;
                box-shadow: 0 8px 20px rgba(11, 25, 44, 0.25);
                border: 1px solid #1e3a5f;
            }
            .controls {
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 10px;
                margin-bottom: 20px;
            }
            .btn {
                background: linear-gradient(90deg, #0284c7, #38bdf8);
                color: #0b192c;
                border: none;
                padding: 10px 22px;
                border-radius: 8px;
                font-weight: 800;
                font-size: 14px;
                cursor: pointer;
                transition: transform 0.15s, box-shadow 0.15s;
            }
            .btn:hover { transform: translateY(-2px); box-shadow: 0 4px 14px rgba(56, 189, 248, 0.5); }
            .btn-reset {
                background: rgba(255,255,255,0.12);
                color: #e2e8f0;
                border: 1px solid rgba(255,255,255,0.25);
                padding: 10px 16px;
                border-radius: 8px;
                font-weight: 600;
                cursor: pointer;
            }
            .canvas {
                position: relative;
                display: flex;
                justify-content: space-between;
                align-items: center;
                height: 150px;
                padding: 0 36px;
                margin: 10px 0 20px 0;
            }
            .wire {
                position: absolute;
                top: 50%;
                left: 80px;
                right: 80px;
                height: 4px;
                background: #1e3a5f;
                transform: translateY(-50%);
                z-index: 1;
            }
            .wire-active {
                position: absolute;
                top: 50%;
                left: 80px;
                width: 0%;
                height: 4px;
                background: linear-gradient(90deg, #38bdf8, #22c55e);
                transform: translateY(-50%);
                z-index: 2;
                transition: width 0.8s linear;
            }
            .node {
                position: relative;
                z-index: 3;
                background: #132a46;
                border: 2px solid #38bdf8;
                border-radius: 12px;
                width: 115px;
                padding: 12px 8px;
                text-align: center;
                transition: all 0.3s;
            }
            .node.active {
                border-color: #22c55e;
                box-shadow: 0 0 18px rgba(34, 197, 94, 0.55);
                transform: scale(1.06);
            }
            .node .icon { font-size: 32px; }
            .node .label { font-weight: 700; font-size: 13px; margin-top: 4px; }
            .node .ip { font-size: 11px; color: #7dd3fc; font-family: monospace; }
            #packet {
                position: absolute;
                top: 50%;
                left: 90px;
                transform: translate(-50%, -50%);
                background: #facc15;
                color: #0b192c;
                font-weight: 800;
                font-size: 11px;
                padding: 6px 10px;
                border-radius: 6px;
                z-index: 4;
                opacity: 0;
                box-shadow: 0 0 14px rgba(250, 204, 21, 0.8);
                transition: left 1.2s ease-in-out, opacity 0.3s;
                white-space: nowrap;
            }
            .info-grid {
                display: grid;
                grid-template-columns: repeat(3, 1fr);
                gap: 12px;
            }
            .info-card {
                background: rgba(255, 255, 255, 0.06);
                border: 1px solid rgba(56, 189, 248, 0.2);
                border-radius: 10px;
                padding: 12px;
                transition: all 0.3s;
            }
            .info-card.highlight {
                background: rgba(14, 165, 233, 0.22);
                border-color: #38bdf8;
                box-shadow: 0 0 12px rgba(56, 189, 248, 0.35);
            }
            .info-card h4 { margin: 0 0 6px 0; font-size: 14px; color: #38bdf8; }
            .info-card p { margin: 0; font-size: 12px; color: #e2e8f0; line-height: 1.5; }
            .status-bar {
                margin-top: 14px;
                padding: 10px 14px;
                background: rgba(0,0,0,0.3);
                border-left: 4px solid #38bdf8;
                border-radius: 6px;
                font-size: 13px;
                color: #e0f2fe;
            }
        </style>
        </head>
        <body>
        <div class="stage">
            <div class="controls">
                <div>
                    <strong style="font-size:16px; color:#38bdf8;">Simulasi Alur Paket Data (TCP/IP)</strong>
                    <div style="font-size:12px; color:#bae6fd;">Pesan: "Halo, Server!"</div>
                </div>
                <div style="display:flex; gap:8px;">
                    <button class="btn" onclick="startSim()">▶ Kirim Paket</button>
                    <button class="btn-reset" onclick="resetSim()">↺ Reset</button>
                </div>
            </div>

            <div class="canvas">
                <div class="wire"></div>
                <div class="wire-active" id="wireActive"></div>
                <div id="packet">📦 DATA</div>

                <div class="node" id="nodeSender">
                    <div class="icon">💻</div>
                    <div class="label">Sender</div>
                    <div class="ip">192.168.1.10</div>
                </div>
                <div class="node" id="nodeRouter">
                    <div class="icon">🛜</div>
                    <div class="label">Router</div>
                    <div class="ip">192.168.1.1</div>
                </div>
                <div class="node" id="nodeReceiver">
                    <div class="icon">🖥️</div>
                    <div class="label">Receiver</div>
                    <div class="ip">10.0.0.5</div>
                </div>
            </div>

            <div class="info-grid">
                <div class="info-card" id="card1">
                    <h4>1. Enkapsulasi (Sender)</h4>
                    <p>Data dibungkus bertahap dengan header TCP (port), header IP (alamat pengirim/tujuan), dan header Frame (MAC Address).</p>
                </div>
                <div class="info-card" id="card2">
                    <h4>2. Routing (Router)</h4>
                    <p>Router membaca IP tujuan (10.0.0.5), mengecek tabel routing, lalu meneruskan paket ke jalur jaringan terbaik.</p>
                </div>
                <div class="info-card" id="card3">
                    <h4>3. Dekapsulasi (Receiver)</h4>
                    <p>Penerima membuka bungkus header satu per satu dari lapisan bawah ke atas hingga pesan asli "Halo, Server!" terbaca.</p>
                </div>
            </div>

            <div class="status-bar" id="statusBar">
                Status: Siap mengirim. Tekan tombol <b>"Kirim Paket"</b> untuk memulai animasi.
            </div>
        </div>

        <script>
            let timers = [];
            function clearAll() {
                timers.forEach(t => clearTimeout(t));
                timers = [];
            }
            function resetSim() {
                clearAll();
                const pkt = document.getElementById('packet');
                const wire = document.getElementById('wireActive');
                pkt.style.opacity = '0';
                pkt.style.left = '90px';
                pkt.innerText = '📦 DATA';
                wire.style.width = '0%';
                ['nodeSender','nodeRouter','nodeReceiver'].forEach(id => document.getElementById(id).classList.remove('active'));
                ['card1','card2','card3'].forEach(id => document.getElementById(id).classList.remove('highlight'));
                document.getElementById('statusBar').innerHTML = 'Status: Siap mengirim. Tekan tombol <b>"Kirim Paket"</b> untuk memulai animasi.';
            }
            function startSim() {
                resetSim();
                const pkt = document.getElementById('packet');
                const wire = document.getElementById('wireActive');
                const status = document.getElementById('statusBar');

                document.getElementById('nodeSender').classList.add('active');
                document.getElementById('card1').classList.add('highlight');
                pkt.style.opacity = '1';
                pkt.style.left = '95px';
                pkt.innerText = '📦 [ETH|IP|TCP|DATA]';
                status.innerHTML = '<b>Tahap 1 — Enkapsulasi:</b> Komputer pengirim membungkus data menjadi paket lengkap dengan alamat IP & MAC.';

                timers.push(setTimeout(() => {
                    wire.style.width = '42%';
                    pkt.style.left = '50%';
                    status.innerHTML = '<b>Pengiriman:</b> Paket bergerak melalui kabel/WiFi menuju Router (Default Gateway)...';
                }, 1400));

                timers.push(setTimeout(() => {
                    document.getElementById('nodeSender').classList.remove('active');
                    document.getElementById('card1').classList.remove('highlight');
                    document.getElementById('nodeRouter').classList.add('active');
                    document.getElementById('card2').classList.add('highlight');
                    pkt.innerText = '🔀 ROUTING...';
                    status.innerHTML = '<b>Tahap 2 — Routing:</b> Router membaca IP tujuan <code>10.0.0.5</code> dan menentukan jalur tercepat.';
                }, 2800));

                timers.push(setTimeout(() => {
                    pkt.innerText = '📦 [ETH|IP|TCP|DATA]';
                    wire.style.width = '82%';
                    pkt.style.left = 'calc(100% - 95px)';
                    status.innerHTML = '<b>Penerusan:</b> Paket diteruskan oleh Router menuju jaringan komputer penerima...';
                }, 4300));

                timers.push(setTimeout(() => {
                    document.getElementById('nodeRouter').classList.remove('active');
                    document.getElementById('card2').classList.remove('highlight');
                    document.getElementById('nodeReceiver').classList.add('active');
                    document.getElementById('card3').classList.add('highlight');
                    pkt.innerText = '✅ "Halo, Server!"';
                    status.innerHTML = '<b>Tahap 3 — Dekapsulasi (Selesai!):</b> Header dibuka oleh penerima. Pesan <i>"Halo, Server!"</i> diterima dengan utuh.';
                }, 5700));
            }
        </script>
        </body>
        </html>
        """
        components.html(packet_html, height=430, scrolling=False)

    # --- TAB 2: VISUALISASI TOPOLOGI ---
    with tab2:
        topo_choice = st.selectbox(
            "Pilih Topologi Jaringan untuk Melihat Diagram Animasi & Penjelasan:",
            ["Star (Bintang)", "Bus (Garis Lurus)", "Ring (Cincin)", "Mesh (Penuh)"],
        )

        topo_data = {
            "Star (Bintang)": {
                "kelebihan": "Mudah dipasang dan dikembangkan; jika satu kabel klien putus, komputer lain tetap berjalan normal.",
                "kekurangan": "Jika perangkat pusat (Switch/Hub) rusak, seluruh jaringan lumpuh; membutuhkan lebih banyak kabel.",
                "kasus": "Laboratorium komputer sekolah, jaringan kantor modern, dan jaringan WiFi rumah.",
                "svg": """
                    <line x1="250" y1="125" x2="250" y2="35" class="link"/>
                    <line x1="250" y1="125" x2="115" y2="125" class="link"/>
                    <line x1="250" y1="125" x2="385" y2="125" class="link"/>
                    <line x1="250" y1="125" x2="160" y2="215" class="link"/>
                    <line x1="250" y1="125" x2="340" y2="215" class="link"/>
                    <circle cx="250" cy="125" r="28" fill="#0284c7" stroke="#38bdf8" stroke-width="3"/>
                    <text x="250" y="130" text-anchor="middle" fill="white" font-size="11" font-weight="bold">SWITCH</text>
                    <g class="pc"><circle cx="250" cy="35" r="19"/><text x="250" y="39">PC 1</text></g>
                    <g class="pc"><circle cx="115" cy="125" r="19"/><text x="115" y="129">PC 2</text></g>
                    <g class="pc"><circle cx="385" cy="125" r="19"/><text x="385" y="129">PC 3</text></g>
                    <g class="pc"><circle cx="160" cy="215" r="19"/><text x="160" y="219">PC 4</text></g>
                    <g class="pc"><circle cx="340" cy="215" r="19"/><text x="340" y="219">PC 5</text></g>
                """,
            },
            "Bus (Garis Lurus)": {
                "kelebihan": "Hemat biaya dan penggunaan kabel sangat sedikit; instalasi awal sederhana.",
                "kekurangan": "Jika kabel utama (backbone) putus, seluruh jaringan mati; rentan tabrakan data (collision) saat trafik padat.",
                "kasus": "Jaringan komputer generasi lama atau instalasi sementara skala sangat kecil.",
                "svg": """
                    <line x1="50" y1="125" x2="450" y2="125" stroke="#38bdf8" stroke-width="5"/>
                    <rect x="42" y="114" width="12" height="22" fill="#facc15" rx="2"/>
                    <rect x="446" y="114" width="12" height="22" fill="#facc15" rx="2"/>
                    <text x="50" y="155" text-anchor="middle" fill="#fde047" font-size="10">Terminator</text>
                    <text x="450" y="155" text-anchor="middle" fill="#fde047" font-size="10">Terminator</text>
                    <line x1="120" y1="125" x2="120" y2="60" class="link"/>
                    <line x1="250" y1="125" x2="250" y2="60" class="link"/>
                    <line x1="380" y1="125" x2="380" y2="60" class="link"/>
                    <line x1="185" y1="125" x2="185" y2="190" class="link"/>
                    <line x1="315" y1="125" x2="315" y2="190" class="link"/>
                    <g class="pc"><circle cx="120" cy="60" r="19"/><text x="120" y="64">PC 1</text></g>
                    <g class="pc"><circle cx="250" cy="60" r="19"/><text x="250" y="64">PC 2</text></g>
                    <g class="pc"><circle cx="380" cy="60" r="19"/><text x="380" y="64">PC 3</text></g>
                    <g class="pc"><circle cx="185" cy="190" r="19"/><text x="185" y="194">PC 4</text></g>
                    <g class="pc"><circle cx="315" cy="190" r="19"/><text x="315" y="194">PC 5</text></g>
                """,
            },
            "Ring (Cincin)": {
                "kelebihan": "Aliran data searah sehingga meminimalkan tabrakan data; performa stabil pada beban sedang.",
                "kekurangan": "Jika satu node/kabel terputus, seluruh cincin terganggu (tanpa dual-ring); sulit menambah perangkat baru.",
                "kasus": "Jaringan backbone fiber optik antar gedung (menggunakan teknologi FDDI atau SONET).",
                "svg": """
                    <circle cx="250" cy="125" r="85" fill="none" class="link"/>
                    <g class="pc"><circle cx="250" cy="40" r="19"/><text x="250" y="44">PC 1</text></g>
                    <g class="pc"><circle cx="331" cy="99" r="19"/><text x="331" y="103">PC 2</text></g>
                    <g class="pc"><circle cx="300" cy="194" r="19"/><text x="300" y="198">PC 3</text></g>
                    <g class="pc"><circle cx="200" cy="194" r="19"/><text x="200" y="198">PC 4</text></g>
                    <g class="pc"><circle cx="169" cy="99" r="19"/><text x="169" y="103">PC 5</text></g>
                """,
            },
            "Mesh (Penuh)": {
                "kelebihan": "Keandalan dan keamanan sangat tinggi; jika satu jalur putus, data otomatis lewat jalur lain (redundansi).",
                "kekurangan": "Biaya sangat mahal karena butuh banyak kabel/port dan konfigurasi yang rumit.",
                "kasus": "Jaringan inti internet (ISP backbone), sistem perbankan kritis, dan komunikasi militer.",
                "svg": """
                    <line x1="250" y1="40" x2="335" y2="102" class="link"/>
                    <line x1="250" y1="40" x2="303" y2="200" class="link"/>
                    <line x1="250" y1="40" x2="197" y2="200" class="link"/>
                    <line x1="250" y1="40" x2="165" y2="102" class="link"/>
                    <line x1="335" y1="102" x2="303" y2="200" class="link"/>
                    <line x1="335" y1="102" x2="197" y2="200" class="link"/>
                    <line x1="335" y1="102" x2="165" y2="102" class="link"/>
                    <line x1="303" y1="200" x2="197" y2="200" class="link"/>
                    <line x1="303" y1="200" x2="165" y2="102" class="link"/>
                    <line x1="197" y1="200" x2="165" y2="102" class="link"/>
                    <g class="pc"><circle cx="250" cy="40" r="19"/><text x="250" y="44">N1</text></g>
                    <g class="pc"><circle cx="335" cy="102" r="19"/><text x="335" y="106">N2</text></g>
                    <g class="pc"><circle cx="303" cy="200" r="19"/><text x="303" y="204">N3</text></g>
                    <g class="pc"><circle cx="197" cy="200" r="19"/><text x="197" y="204">N4</text></g>
                    <g class="pc"><circle cx="165" cy="102" r="19"/><text x="165" y="106">N5</text></g>
                """,
            },
        }

        info = topo_data[topo_choice]
        col_diag, col_info = st.columns([1.2, 1])

        with col_diag:
            svg_html = f"""
            <style>
                body {{ margin:0; background:transparent; font-family: sans-serif; }}
                .box {{
                    background: linear-gradient(135deg, #0b192c, #102a43);
                    border-radius: 14px;
                    padding: 16px;
                    text-align: center;
                    border: 1px solid #1e3a5f;
                }}
                .link {{
                    stroke: #38bdf8;
                    stroke-width: 2.5;
                    stroke-dasharray: 7 5;
                    animation: dash 1.2s linear infinite;
                }}
                @keyframes dash {{
                    to {{ stroke-dashoffset: -12; }}
                }}
                .pc circle {{ fill: #1e3a5f; stroke: #22d3ee; stroke-width: 2.5; }}
                .pc text {{ fill: #f8fafc; font-size: 11px; font-weight: bold; text-anchor: middle; }}
            </style>
            <div class="box">
                <div style="color:#38bdf8; font-weight:bold; margin-bottom:6px;">Diagram Animasi: Topologi {topo_choice}</div>
                <svg viewBox="0 0 500 250" width="100%" height="260">
                    {info['svg']}
                </svg>
            </div>
            """
            components.html(svg_html, height=310, scrolling=False)

        with col_info:
            st.markdown(
                f"""
                <div class="cyber-card">
                    <h3>📌 Topologi {topo_choice}</h3>
                    <p><b style="color:#15803d;">✅ Kelebihan:</b><br>{info['kelebihan']}</p>
                    <p><b style="color:#b91c1c;">⚠️ Kekurangan:</b><br>{info['kekurangan']}</p>
                    <p><b style="color:#0369a1;">🏢 Studi Kasus Penggunaan:</b><br>{info['kasus']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# -----------------------------------------------------------------------------
# MENU 4: KALKULATOR & SIMULASI IP ADDRESS / SUBNETTING
# -----------------------------------------------------------------------------
elif menu == "🧮 Kalkulator IP & Subnetting":
    st.markdown(
        """
        <div class="hero-box" style="padding:1.4rem 1.8rem;">
            <h1 style="font-size:1.6rem;">🧮 Kalkulator IP Address & Subnetting</h1>
            <p>Masukkan alamat IPv4 dan Prefix/CIDR untuk melihat hasil perhitungan otomatis lengkap dengan penjelasan langkah demi langkah.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_in1, col_in2 = st.columns([2, 1])
    with col_in1:
        ip_input = st.text_input("Masukkan IP Address:", value="192.168.10.0", placeholder="Contoh: 192.168.10.0")
    with col_in2:
        cidr = st.slider("Pilih Prefix / CIDR:", min_value=8, max_value=30, value=24)

    try:
        network = ipaddress.IPv4Network(f"{ip_input.strip()}/{cidr}", strict=False)
        subnet_mask = str(network.netmask)
        network_id = str(network.network_address)
        broadcast_id = str(network.broadcast_address)
        total_ips = network.num_addresses
        usable_hosts = max(total_ips - 2, 0)
        first_host = str(network.network_address + 1) if usable_hosts > 0 else "-"
        last_host = str(network.broadcast_address - 1) if usable_hosts > 0 else "-"
        host_bits = 32 - cidr

        st.markdown("### 📊 Hasil Perhitungan Subnet")
        m1, m2, m3 = st.columns(3)
        with m1:
            st.markdown(f'<div class="metric-box"><div class="metric-label">Subnet Mask</div><div class="metric-value">{subnet_mask}</div></div>', unsafe_allow_html=True)
        with m2:
            st.markdown(f'<div class="metric-box"><div class="metric-label">Network ID</div><div class="metric-value">{network_id}/{cidr}</div></div>', unsafe_allow_html=True)
        with m3:
            st.markdown(f'<div class="metric-box"><div class="metric-label">Broadcast ID</div><div class="metric-value">{broadcast_id}</div></div>', unsafe_allow_html=True)

        m4, m5, m6 = st.columns(3)
        with m4:
            st.markdown(f'<div class="metric-box"><div class="metric-label">Host Pertama</div><div class="metric-value">{first_host}</div></div>', unsafe_allow_html=True)
        with m5:
            st.markdown(f'<div class="metric-box"><div class="metric-label">Host Terakhir</div><div class="metric-value">{last_host}</div></div>', unsafe_allow_html=True)
        with m6:
            st.markdown(f'<div class="metric-box"><div class="metric-label">Jumlah Host Valid</div><div class="metric-value">{usable_hosts:,}</div></div>', unsafe_allow_html=True)

        bin_mask = ".".join(f"{int(o):08b}" for o in subnet_mask.split("."))
        st.markdown("### 🔎 Penjelasan Langkah demi Langkah")
        st.markdown(
            f"""
            <div class="cyber-card">
                <ol style="line-height: 1.9;">
                    <li><b>Konversi Prefix /{cidr} ke Biner Subnet Mask:</b><br>
                    IPv4 memiliki total <b>32 bit</b>. Prefix <code>/{cidr}</code> berarti ada <b>{cidr} bit angka 1</b> (bagian Network) dan <b>{host_bits} bit angka 0</b> (bagian Host).<br>
                    Biner: <code>{bin_mask}</code> → Desimal: <b>{subnet_mask}</b>.</li>
                    <li><b>Menghitung Total IP & Host Valid:</b><br>
                    Rumus Total IP = <code>2^(bit host) = 2^{host_bits} = {total_ips:,} alamat</code>.<br>
                    Rumus Host yang bisa dipakai = <code>Total IP - 2 = {total_ips:,} - 2 = {usable_hosts:,} host</code>
                    <i>(dikurangi 1 untuk Network ID dan 1 untuk Broadcast ID)</i>.</li>
                    <li><b>Menentukan Network ID & Broadcast ID:</b><br>
                    • <b>Network ID</b> (alamat paling awal, tidak bisa dipakai perangkat): <code>{network_id}</code><br>
                    • <b>Broadcast ID</b> (alamat paling akhir untuk kirim pesan ke semua host): <code>{broadcast_id}</code></li>
                    <li><b>Range IP Host yang Bisa Dipasang ke Komputer/Perangkat:</b><br>
                    Mulai dari <code>{first_host}</code> sampai dengan <code>{last_host}</code>.</li>
                </ol>
            </div>
            """,
            unsafe_allow_html=True,
        )

    except ValueError:
        st.error("Format IP Address tidak valid! Pastikan Anda memasukkan format IPv4 yang benar, misalnya `192.168.10.0`.")

# -----------------------------------------------------------------------------
# MENU 5: KUIS INTERAKTIF EVALUASI (10 SOAL)
# -----------------------------------------------------------------------------
elif menu == "📝 Kuis Interaktif (10 Soal)":
    st.markdown(
        """
        <div class="hero-box" style="padding:1.4rem 1.8rem;">
            <h1 style="font-size:1.6rem;">📝 Kuis Evaluasi Jaringan Komputer</h1>
            <p>Pilih jawaban yang paling tepat pada 10 soal di bawah ini, lalu tekan tombol <b>Periksa Jawaban & Lihat Skor</b> untuk melihat nilai serta pembahasannya.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    quiz_questions = [
        {
            "q": "1. Proses pembungkusan data dengan header pada setiap lapisan (layer) sebelum dikirimkan melalui media jaringan disebut...",
            "options": ["Dekapsulasi", "Enkapsulasi", "Routing", "Fragmentasi"],
            "answer": "Enkapsulasi",
            "exp": "Enkapsulasi adalah proses menambahkan header pada data saat turun dari layer aplikasi menuju layer fisik di sisi pengirim.",
        },
        {
            "q": "2. Perangkat jaringan yang bekerja pada Layer 3 (Network) untuk menghubungkan dua jaringan berbeda serta menentukan jalur paket adalah...",
            "options": ["Hub", "Repeater", "Switch Unmanaged", "Router"],
            "answer": "Router",
            "exp": "Router bekerja di Network Layer (Layer 3) dengan membaca alamat IP tujuan untuk meneruskan paket antar jaringan yang berbeda.",
        },
        {
            "q": "3. Pada topologi jaringan manakah seluruh komputer terhubung ke satu perangkat pusat seperti Switch?",
            "options": ["Bus", "Ring", "Star", "Mesh"],
            "answer": "Star",
            "exp": "Topologi Star (Bintang) menghubungkan setiap perangkat ke satu titik pusat (Switch/Hub).",
        },
        {
            "q": "4. Topologi jaringan yang memiliki keandalan tertinggi karena setiap node saling terhubung langsung satu sama lain adalah...",
            "options": ["Mesh", "Bus", "Star", "Linear"],
            "answer": "Mesh",
            "exp": "Topologi Mesh menyediakan banyak jalur cadangan (redundansi), sehingga sangat tahan terhadap gangguan satu jalur.",
        },
        {
            "q": "5. Urutan model referensi OSI yang memiliki 7 lapisan terdiri dari lapisan terbawah hingga teratas. Lapisan ke-1 (paling bawah) adalah...",
            "options": ["Data Link", "Network", "Physical", "Session"],
            "answer": "Physical",
            "exp": "Layer 1 pada model OSI adalah Physical Layer yang menangani transmisi bit mentah berupa sinyal listrik, cahaya, atau gelombang radio.",
        },
        {
            "q": "6. Berapa jumlah bit pada sebuah alamat IPv4?",
            "options": ["16 bit", "32 bit", "64 bit", "128 bit"],
            "answer": "32 bit",
            "exp": "IPv4 terdiri dari 32 bit yang dibagi menjadi 4 oktet (masing-masing 8 bit), sedangkan IPv6 terdiri dari 128 bit.",
        },
        {
            "q": "7. Berapakah Subnet Mask dalam bentuk desimal untuk prefix /24?",
            "options": ["255.0.0.0", "255.255.0.0", "255.255.255.0", "255.255.255.128"],
            "answer": "255.255.255.0",
            "exp": "/24 berarti 24 bit pertama bernilai 1 (11111111.11111111.11111111.00000000) yang sama dengan 255.255.255.0.",
        },
        {
            "q": "8. Pada jaringan 192.168.1.0/24, berapakah jumlah alamat IP host yang valid dan bisa dipakai oleh perangkat?",
            "options": ["256", "255", "254", "252"],
            "answer": "254",
            "exp": "Total IP adalah 2^8 = 256. Dikurangi 2 alamat (Network ID 192.168.1.0 dan Broadcast ID 192.168.1.255), hasilnya 254 host.",
        },
        {
            "q": "9. Alamat khusus yang digunakan untuk mengirimkan pesan ke seluruh perangkat di dalam satu subnet disebut...",
            "options": ["Network ID", "Broadcast ID", "Default Gateway", "Loopback Address"],
            "answer": "Broadcast ID",
            "exp": "Broadcast ID adalah alamat IP paling akhir dalam suatu subnet yang berfungsi meneruskan pesan ke semua host di jaringan tersebut.",
        },
        {
            "q": "10. Proses membuka kembali header paket data dari lapisan bawah ke atas di komputer penerima disebut...",
            "options": ["Enkapsulasi", "Dekapsulasi", "Subnetting", "Forwarding"],
            "answer": "Dekapsulasi",
            "exp": "Dekapsulasi terjadi di sisi penerima (Receiver) untuk melepaskan header satu per satu hingga pesan asli bisa dibaca oleh aplikasi.",
        },
    ]

    with st.form("quiz_form"):
        user_answers = []
        for idx, item in enumerate(quiz_questions):
            st.markdown(f"**{item['q']}**")
            choice = st.radio(
                f"Pilih jawaban soal {idx+1}:",
                item["options"],
                index=None,
                key=f"q_{idx}",
                label_visibility="collapsed",
            )
            user_answers.append(choice)
            st.markdown("<hr style='margin: 10px 0; border-color: #e2e8f0;'>", unsafe_allow_html=True)

        submitted = st.form_submit_button("✅ Periksa Jawaban & Lihat Skor", use_container_width=True)

    if submitted:
        score = 0
        for item, ans in zip(quiz_questions, user_answers):
            if ans == item["answer"]:
                score += 10

        if score >= 80:
            category = "Sangat Baik 🌟"
            bg_color = "#dcfce7"
            border_color = "#16a34a"
            text_color = "#166534"
        elif score >= 60:
            category = "Baik 👍"
            bg_color = "#dbeafe"
            border_color = "#2563eb"
            text_color = "#1e40af"
        else:
            category = "Perlu Belajar Lagi 📚"
            bg_color = "#fef3c7"
            border_color = "#d97706"
            text_color = "#92400e"

        st.markdown(
            f"""
            <div style="background:{bg_color}; border:2px solid {border_color}; border-radius:12px; padding:1.2rem; text-align:center; margin: 1rem 0;">
                <h2 style="margin:0; color:{text_color};">Skor Akhir Kamu: {score} / 100</h2>
                <p style="margin:6px 0 0 0; font-size:1.1rem; font-weight:700; color:{text_color};">Kategori: {category}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Pembahasan Setiap Soal")
        for idx, (item, ans) in enumerate(zip(quiz_questions, user_answers)):
            if ans == item["answer"]:
                st.success(f"**Soal {idx+1}: Benar!** (Jawaban: {item['answer']}) — {item['exp']}")
            else:
                dipilih = ans if ans is not None else "Belum dijawab"
                st.error(
                    f"**Soal {idx+1}: Kurang Tepat.** Jawabanmu: *{dipilih}* | Kunci: **{item['answer']}** — {item['exp']}"
                )

# -----------------------------------------------------------------------------
# FOOTER BRANDING
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="custom-footer">
        <strong>Copyright &copy; Firstodia Q.A</strong> - Media Pembelajaran Informatika Kelas XI
    </div>
    """,
    unsafe_allow_html=True,
)
