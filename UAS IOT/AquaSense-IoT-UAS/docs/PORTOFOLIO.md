# PORTOFOLIO UAS – AquaSense

## Identitas
- Nama: Brilian Al-Amin
- NIM: 2505101064L
- Kelas: 5A RPL
- Mata kuliah: Internet of Things
- Judul: AquaSense – Sistem Monitoring Sensor Berbasis MQTT dan Node-RED

## A. Project Feature
1. **Client simulator:** menghasilkan nilai sensor sentuh, suhu, dan kelembapan simulasi.
2. **MQTT Publisher:** mengirimkan payload JSON ke topic `aquasense/monitoring`.
3. **MQTT Broker:** Mosquitto menerima dan meneruskan pesan.
4. **MQTT Subscriber:** Node-RED berlangganan topic dan memproses payload.
5. **Dashboard:** menampilkan gauge nilai touch, status, suhu, kelembapan, serta grafik real-time.
6. **Logging:** aktivitas publisher, broker, dan Node-RED dapat diperiksa.

## B. Alur sistem
```text
Python Client Simulator
        |
        | MQTT Publish (QoS 1)
        v
Mosquitto Broker :1883
        |
        | MQTT Subscribe: aquasense/monitoring
        v
Node-RED (JSON + Function + Debug)
        |
        v
FlowFuse Dashboard
```

## C. Daftar screenshot yang wajib diambil
Ambil screenshot asli dari komputer setelah sistem berhasil dijalankan. Jangan menggunakan gambar ilustrasi sebagai bukti pengujian.

| No. | Bukti screenshot | Bagian yang harus terlihat |
|---|---|---|
| 1 | Repository GitHub | Nama repo dan daftar folder/file |
| 2 | Docker Desktop | Container Mosquitto, Node-RED, dan client berstatus Running |
| 3 | PowerShell | Perintah `docker compose up -d --build` berhasil |
| 4 | Log Client | Baris `[PUBLISH]` dengan JSON dan topic |
| 5 | Node-RED Flow | Node MQTT In, JSON, Function, Debug, dan widget dashboard |
| 6 | MQTT Connected | Status connected pada node MQTT In |
| 7 | Node-RED Debug | Payload JSON masuk secara berkala |
| 8 | Dashboard | Gauge nilai touch, status, suhu, kelembapan, dan grafik |
| 9 | Pengujian perubahan | Dashboard menunjukkan nilai berubah setelah beberapa detik |
| 10 | README GitHub | Bagian deskripsi, struktur folder, dan cara menjalankan |

## D. Tabel pengujian
Isi kolom hasil berdasarkan pengujian nyata. Jangan menyatakan berhasil sebelum bukti terlihat.

| No. | Skenario | Langkah pengujian | Hasil yang diharapkan | Hasil aktual |
|---|---|---|---|---|
| 1 | Container server | `docker compose ps` | Container Up/Running | Isi setelah uji |
| 2 | Client publish | Lihat log client | Payload terkirim ke topic | Isi setelah uji |
| 3 | Broker MQTT | Lihat log Mosquitto | Koneksi client tercatat | Isi setelah uji |
| 4 | Node-RED subscribe | Periksa MQTT In dan Debug | JSON diterima | Isi setelah uji |
| 5 | Dashboard | Buka halaman dashboard | Nilai dan grafik tampil | Isi setelah uji |
| 6 | Update data | Amati selama 30 detik | Nilai berubah berkala | Isi setelah uji |

## E. Kesimpulan
Proyek ini mendemonstrasikan komunikasi IoT dari client ke server menggunakan protokol MQTT. Data simulasi dipublikasikan ke Mosquitto, diterima Node-RED melalui mekanisme subscribe, kemudian ditampilkan pada dashboard monitoring. Sistem dapat dikembangkan dengan mengganti simulator menjadi sensor fisik ESP32.
