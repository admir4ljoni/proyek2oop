class MenuConsole:
    def __init__(self, layanan):
        self.layanan = layanan

    def jalankan(self):
        pilihan = {
            "1": self.menu_tambah,
            "2": self.menu_cari,
            "3": self.menu_ubah,
            "4": self.menu_hapus,
            "5": self.menu_semua,
            "6": self.menu_log,
        }
        while True:
            print("\n=== PERPUSTAKAAN ===")
            print("1. Tambah Buku")
            print("2. Cari Buku")
            print("3. Ubah Buku")
            print("4. Hapus Buku")
            print("5. Lihat Semua Buku")
            print("6. Lihat Log")
            print("0. Keluar")
            p = input("Pilih: ").strip()
            if p == "0":
                print("Sampai jumpa!")
                break
            aksi = pilihan.get(p)
            if aksi:
                aksi()
            else:
                print("Pilihan tidak valid.")

    def _baca_tahun(self, teks):
        try:
            return int(teks)
        except ValueError:
            return None

    def menu_tambah(self):
        kode = input("Kode   : ").strip()
        judul = input("Judul  : ").strip()
        penulis = input("Penulis: ").strip()
        tahun = self._baca_tahun(input("Tahun  : ").strip())
        if not (kode and judul and penulis):
            print("Kode, judul, dan penulis tidak boleh kosong.")
            return
        if tahun is None:
            print("Tahun harus berupa angka.")
            return
        if self.layanan.tambah(kode, judul, penulis, tahun):
            print("Buku berhasil ditambahkan.")
        else:
            print("Kode buku sudah ada, gunakan kode lain.")

    def menu_cari(self):
        kode = input("Kode buku: ").strip()
        buku = self.layanan.cari(kode)
        if buku:
            print(buku)
        else:
            print("Buku tidak ditemukan.")

    def menu_ubah(self):
        kode = input("Kode buku yang diubah: ").strip()
        buku = self.layanan.cari(kode)
        if not buku:
            print("Buku tidak ditemukan.")
            return
        print(buku)
        print("(kosongkan lalu Enter jika tidak ingin mengubah)")
        judul = input(f"Judul baru [{buku.judul}]: ").strip() or buku.judul
        penulis = input(f"Penulis baru [{buku.penulis}]: ").strip() or buku.penulis
        tahun_input = input(f"Tahun baru [{buku.tahun}]: ").strip()
        if tahun_input:
            try:
                tahun = int(tahun_input)  # tahun hanya diminta SATU kali
            except ValueError:
                print("Tahun harus berupa angka.")
                return
        else:
            tahun = buku.tahun
        self.layanan.ubah(kode, judul, penulis, tahun)
        print("Buku berhasil diperbarui.")

    def menu_hapus(self):
        kode = input("Kode buku yang dihapus: ").strip()
        buku = self.layanan.cari(kode)
        if not buku:
            print("Buku tidak ditemukan.")
            return
        print(buku)
        if input("Yakin hapus? (y/n): ").strip().lower() == "y":
            self.layanan.hapus(kode)
            print("Buku berhasil dihapus.")
        else:
            print("Penghapusan dibatalkan.")

    def menu_semua(self):
        daftar = self.layanan.semua()
        if not daftar:
            print("Belum ada data buku.")
            return
        for b in daftar:
            print(f"{b.kode:<8}| {b.judul:<30}| {b.penulis:<25}| {b.tahun}")

    def menu_log(self):
        riwayat = self.layanan.riwayat_log()
        if not riwayat:
            print("Log masih kosong.")
            return
        print(f"{'ID':<5}{'Jenis':<10}Waktu")
        for id_, jenis, waktu in riwayat:
            print(f"{id_:<5}{jenis:<10}{waktu}")