# CHECKPOINT — SETUP PAPERCLIP LOKAL
**Tanggal:** 20 Oktober 2026  
**Status:** PAUSE — audit Docker belum selesai, belum ada container Paperclip yang dijalankan.

## 1. Tujuan akhir
Menjalankan Paperclip secara lokal di laptop Windows menggunakan Docker jika layak, lalu mengintegrasikan OpenCode sebagai agent dengan kebijakan izin dan workspace yang terisolasi.

Prioritas:
- Jangan menghabiskan waktu berjam-jam untuk build yang kemungkinan tidak kuat dijalankan laptop.
- Utamakan audit read-only melalui OpenCode atau perintah diagnostik.
- Jangan mengubah konfigurasi, menghapus cache, menjalankan container, atau melakukan build tanpa meninjau risikonya terlebih dahulu.
- Usahakan memanfaatkan autentikasi OpenCode yang sudah tersedia secara resmi, tanpa mengasumsikan sesi OpenCode Desktop otomatis bisa dipakai Paperclip.

## 2. Kondisi Paperclip saat ini
- Repository: `~/paperclip` di Ubuntu WSL2.
- Commit yang terakhir diaudit: `b448710986d0e79d73341c07470459fa11956965`.
- Branch: `master`.
- Node.js `v24.22.0`, npm `11.19.1`, pnpm `9.15.4`, Rust `1.97.1`.
- Instalasi dependensi berhasil.
- Paperclip **pernah berhasil berjalan dari source** melalui `pnpm dev`.
- UI: `http://localhost:3100`
- Health endpoint: `http://localhost:3100/api/health`
- Embedded PostgreSQL juga berhasil berjalan.
- `pnpm-lock.yaml` berubah akibat pembaruan lockfile saat instalasi. **Jangan reset, commit, atau pulihkan file ini secara otomatis.**
- Status Git terakhir: ` M pnpm-lock.yaml`.

## 3. Kondisi Docker
- Docker Desktop `4.95.0`.
- Docker Engine `29.8.2`, berhasil diakses dari Windows saat audit.
- Docker Engine dialokasikan sekitar **3,7 GiB RAM dan 4 CPU**.
- Build cache sekitar **15,22 GB**. Jangan hapus atau prune; cache mungkin berguna untuk build berikutnya.
- Docker CLI belum tersedia langsung di WSL. Integrasi WSL untuk Ubuntu perlu diperiksa.
- Dua percobaan build sebelumnya dihentikan setelah sekitar 30 menit karena batas waktu audit. Belum ada bukti yang memastikan build selesai atau gagal.
- Belum ada image atau container Paperclip yang terverifikasi.
- Dockerfile memiliki tahapan build Node.js dan Rust; konfigurasi heap Node.js mencapai 4096 MB. Target default `cloud` tampak lebih berat.
- **Jangan menjalankan build atau `docker compose up` dahulu.** Periksa Dockerfile, target build, kebutuhan RAM, dan jalur deployment terlebih dahulu.

## 4. Kondisi OpenCode
- OpenCode Desktop Windows `2.0.32`.
- CLI bawaan Desktop tersedia di:
  `C:\Users\Asus\AppData\Roaming\ai.opencode.desktop\cli\2.0.32-x64\opencode-cli.exe`
- CLI melaporkan `opencode v2.0.32`.
- `opencode` belum tersedia pada PATH Ubuntu WSL.
- `opencode auth list` menampilkan integrasi OpenAI berstatus `stored`. Ini belum membuktikan bahwa Paperclip dapat menggunakan sesi tersebut.
- Jangan mengekspor autentikasi, menyalin database/kuki Desktop, atau membaca maupun memindahkan kredensial.
- Adapter Paperclip `opencode-local` menggunakan `opencode run --format json`; secara default ia mencari executable `opencode`.
- Kebijakan izin agent harus ditinjau dengan serius. Mode melewati izin berbahaya secara default pada konfigurasi adapter yang diaudit; jangan mengaktifkan agent dengan akses luas ke host sebelum sandbox, workspace, dan aturan izin disiapkan.

## 5. Langkah lanjutan ketika kembali
Lakukan secara berurutan, tanpa build atau perubahan konfigurasi terlebih dahulu:

1. **Audit read-only Dockerfile dan Compose** di `~/paperclip`: cari file Docker terkait, target `FROM`, target build, pengaturan heap, serta dependensi runner.
2. Periksa secara visual status Docker Desktop → Settings → Resources → WSL Integration untuk Ubuntu. Jangan ubah apa pun sebelum hasilnya ditinjau.
3. Tentukan apakah Docker masih realistis untuk RAM yang tersedia, atau apakah lebih masuk akal mempertahankan source install yang sudah berjalan.
4. Jika Docker layak, susun rencana build yang hemat sumber daya dan bisa dilanjutkan jika terputus.
5. Setelah Paperclip stabil, audit integrasi OpenCode dan opsi autentikasi resmi.
6. Sebelum mengaktifkan agent, tetapkan workspace terisolasi, izin minimum, dan batas akses.

## 6. Batas tindakan
Sampai ada persetujuan baru:
- Read-only audit boleh dilakukan.
- Jangan build, menjalankan atau menghentikan container, mengubah pengaturan Docker/WSL, memasang paket, mengubah PATH, menghapus cache, mengubah autentikasi, atau menjalankan onboarding.
- Jangan mengubah atau memulihkan `pnpm-lock.yaml` secara otomatis.

## 7. Prompt untuk melanjutkan
“Lanjutkan dari checkpoint Setup Paperclip Lokal. Baca checkpoint ini terlebih dahulu dan gunakan status yang sudah tercatat. Jangan mengulang audit yang sudah selesai tanpa alasan. Mulai dengan audit read-only Dockerfile dan Compose, lalu nilai kelayakan Docker pada laptop saya. Jangan build atau mengubah apa pun tanpa menjelaskan risiko dan meminta persetujuan terlebih dahulu.”
