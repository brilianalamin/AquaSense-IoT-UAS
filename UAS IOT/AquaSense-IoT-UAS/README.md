# AquaSense – Monitoring IoT melalui MQTT dan Node-RED

## 1. Deskripsi proyek
AquaSense adalah proyek UAS Internet of Things untuk menunjukkan alur **Client → MQTT Mosquitto → Server Node-RED → Dashboard**. Client berupa simulator Python yang menerbitkan data sensor simulasi secara berkala.

> Catatan akademik: nilai yang dihasilkan adalah DATA SIMULASI, bukan pembacaan sensor fisik. Proyek ini tetap menggunakan broker MQTT dan proses publish/subscribe sungguhan.

## 2. Fitur
- Simulator client menerbitkan JSON melalui MQTT QoS 1.
- Mosquitto menyediakan MQTT TCP pada port `1883` dan MQTT WebSocket pada `9001`.
- Node-RED melakukan subscribe pada topik `aquasense/monitoring`.
- Flow mem-parsing JSON, menampilkan pesan pada Debug, dan mengirim data ke widget dashboard.
- Dashboard menampilkan nilai touch, status, suhu simulasi, kelembapan simulasi, dan grafik nilai touch.
- Log client dan broker dapat dilihat melalui Docker.

## 3. Struktur repository
```text
AquaSense-IoT-UAS/
├── client/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── simulator.py
├── server/
│   ├── flows.json
│   └── mosquitto.conf
├── docs/
│   └── PORTOFOLIO.md
├── docker-compose.yml
└── README.md
```

## 4. Kebutuhan
- Windows 10/11 64-bit.
- Docker Desktop dengan WSL 2 aktif.
- Browser.
- Koneksi internet saat pertama kali mengunduh image Docker dan memasang palette Node-RED.

Tidak perlu memasang Python, Arduino IDE, ESP32 board, atau sensor fisik untuk menjalankan versi simulator ini. Docker akan memasang dependensi Python di dalam container.

## 5. Cara menjalankan
1. Ekstrak repository.
2. Buka Docker Desktop dan tunggu status berjalan.
3. Buka PowerShell pada folder yang berisi `docker-compose.yml`.
4. Jalankan:
   ```powershell
   docker compose up -d --build
   ```
5. Buka Node-RED: http://localhost:1880
6. Pada Node-RED pilih Menu (☰) → Manage palette → Install.
7. Cari dan install paket `@flowfuse/node-red-dashboard`.
8. Setelah instalasi selesai, buka Menu (☰) → Import → pilih file `server/flows.json` dari folder proyek → Import.
9. Buka tab **AquaSense IoT**, lalu klik **Deploy**.
10. Buka dashboard: http://localhost:1880/dashboard/monitoring
11. Periksa tab Debug di Node-RED. Pesan JSON dari `aquasense/monitoring` akan masuk setiap sekitar 2 detik.

## 6. Perintah pengelolaan
```powershell
# Melihat status seluruh container
docker compose ps

# Melihat log client simulator
docker compose logs -f client-simulator

# Melihat log broker MQTT
docker compose logs -f mosquitto

# Melihat log Node-RED
docker compose logs -f nodered

# Menghentikan container tanpa menghapus data
docker compose stop

# Menjalankan kembali
docker compose start

# Menghentikan dan menghapus container + network (volume data tetap ada)
docker compose down
```

## 7. Detail komunikasi MQTT
- Broker: `localhost` dari komputer host; `mosquitto` dari container lain.
- Port MQTT: `1883`.
- Port WebSocket: `9001`.
- Topic: `aquasense/monitoring`.
- QoS: `1`.
- Payload: JSON dengan field `device`, `nilai_touch`, `status`, `suhu_simulasi`, `kelembapan_simulasi`, dan `timestamp`.

Contoh payload:
```json
{
  "device": "AquaSense-Simulator",
  "nilai_touch": 1540,
  "status": "TERSENTUH",
  "suhu_simulasi": 29.4,
  "kelembapan_simulasi": 62.5,
  "timestamp": "2026-12-24T14:00:00+07:00"
}
```

## 8. Pengujian
- Pastikan `docker compose ps` menunjukkan container berjalan.
- Pastikan log `client-simulator` menunjukkan `[PUBLISH]`.
- Pastikan node MQTT In pada Node-RED berstatus connected.
- Pastikan Debug Messages menampilkan payload JSON.
- Pastikan dashboard menampilkan nilai yang berubah dan grafik bergerak.
- Ambil screenshot sesuai daftar pada `docs/PORTOFOLIO.md`.

## 9. Keamanan
Konfigurasi broker pada proyek demo menggunakan `allow_anonymous true` agar mudah diuji di komputer lokal. Jangan mengekspos port broker ini ke jaringan publik atau menggunakannya untuk sistem produksi. Untuk penerapan nyata, aktifkan autentikasi dan batasi akses jaringan.

## 10. Pengembangan perangkat fisik
Jika kelak tersedia ESP32, client simulator dapat diganti dengan sketch Arduino pada folder `client/esp32_optional/` (jika ditambahkan). ESP32 harus mengirim JSON ke topik yang sama agar flow Node-RED tetap dapat digunakan.

## 11. Client fisik ESP32 (opsional)
Tersedia sketch `client/esp32_optional/AquaSense_ESP32.ino` mengikuti pendekatan pada modul dosen: sensor capacitive touch bawaan ESP32 di GPIO4/T0, ambang 1800, Wi-Fi, dan PubSubClient. Ini membutuhkan ESP32 fisik, Arduino IDE, board ESP32, library PubSubClient, dan alamat IP komputer pada jaringan Wi-Fi yang sama. Versi utama UAS tidak membutuhkan perangkat tersebut.
