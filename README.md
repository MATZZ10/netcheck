# netcheck

Periksa satu target per perintah dari terminal Linux atau Termux. Memerlukan Python 3.8+; khusus perintah `ping`, program sistem `ping` harus tersedia. Tidak perlu memasang paket Python tambahan.

```sh
git clone https://github.com/MATZZ10/netcheck.git
cd netcheck
python3 netcheck.py ping 127.0.0.1
python3 netcheck.py port localhost 8000
python3 netcheck.py http http://localhost:8000/
```

`ping` mengirim satu paket ICMP. `port` mencoba satu koneksi TCP. `http` mengirim permintaan HEAD tanpa mengikuti pengalihan; HTTPS memverifikasi sertifikat. Contoh port dan HTTP memerlukan layanan di port 8000. Jika ping diblokir, layanan TCP masih mungkin dapat diakses.

Kode keluar: `0` berhasil, `1` pemeriksaan gagal (termasuk HTTP 4xx/5xx), `2` kesalahan argumen. Jalankan `python3 test_netcheck.py` untuk menguji tanpa internet.
