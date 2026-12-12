import tkinter as tk
import customtkinter as ctk
import random
import os
import json
import hashlib
import pygame
import sys

def resource_path(relative_path):
    base_path = getattr(sys, '_MEIPASS', os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)

SUARA_BENAR = resource_path("benar.mp3")
pygame.mixer.init()

def bunyikan_suara_benar():
    if os.path.exists(SUARA_BENAR):
        pygame.mixer.music.load(SUARA_BENAR)
        pygame.mixer.music.play()

# Kumpulan warna tema Hisyara
BG_CREAM = "#F6F3EB"        # Latar utama krem hangat
CARD_WHITE = "#FFFFFF"      # Kartu form & pilihan jawaban
GREEN_DARK = "#1E462E"      # Hijau hutan utama (Panel kiri, tombol utama)
GREEN_HOVER = "#143120"     # Hover hijau tua
SAGE_GREEN = "#A7BC9B"      # Kartu SIBI & bingkai soal kuis
SAND_BEIGE = "#DFD4BA"      # Kartu BISINDO & kartu mode
BORDER_SOFT = "#E2DDD0"     # Garis tepi halus
TEXT_DARK = "#1E2420"       # Teks utama gelap
TEXT_MUTED = "#6B726D"      # Teks keterangan abu-abu hangat
ACCENT_ORANGE = "#D96B27"   # Aksen badge / peringatan / timer

# Custom Pop-up
def custom_popup(judul, pesan, tipe="info", konfirmasi=False, aksi_ya=None):
    if tipe == "sukses":
        warna_header, ikon = GREEN_DARK, "✓"
    elif tipe == "peringatan":
        warna_header, ikon = ACCENT_ORANGE, "!"
    elif tipe == "error":
        warna_header, ikon = "#9E2A2B", "✕"
    elif tipe == "petunjuk":
        warna_header, ikon = "#2D5A3E", "💡"
    else:
        warna_header, ikon = GREEN_DARK, "ℹ"

    popup = tk.Toplevel(root)
    popup.title(f"Hisyara - {judul}")
    popup.geometry("400x245")
    popup.configure(bg=BG_CREAM)
    popup.resizable(False, False)
    popup.transient(root)
    popup.grab_set()

    # Memosisikan tepat di tengah layar
    root.update_idletasks()
    x = root.winfo_x() + (root.winfo_width() // 2) - 200
    y = root.winfo_y() + (root.winfo_height() // 2) - 122
    popup.geometry(f"+{x}+{y}")

    header = ctk.CTkFrame(popup, height=55, fg_color=warna_header, corner_radius=0)
    header.pack(fill="x")
    header.pack_propagate(False)

    tk.Label(
        header, text=f"{ikon}  {judul}",
        font=("Arial", 13, "bold"), bg=warna_header, fg=CARD_WHITE
    ).pack(side="left", padx=16, pady=12)

    body = tk.Frame(popup, bg=BG_CREAM, padx=24, pady=18)
    body.pack(fill="both", expand=True)

    tk.Label(
        body, text=pesan, font=("Arial", 10), fg=TEXT_DARK, bg=BG_CREAM, wraplength=345, justify="center"
    ).pack(expand=True)

    bar_button = ctk.CTkFrame(body, fg_color=BG_CREAM)
    bar_button.pack(pady=(8, 0))

    if konfirmasi:
        def klik_ya():
            popup.destroy()
            if aksi_ya:
                aksi_ya()

        ctk.CTkButton(
            bar_button, text="Batal", command=popup.destroy,
            font=("Arial", 11, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
            text_color=TEXT_DARK, border_color=BORDER_SOFT, bg_color=BG_CREAM, border_width=1,
            width=110, height=36, corner_radius=18
        ).pack(side="left", padx=6)

        ctk.CTkButton(
            bar_button, text="Ya", command=klik_ya,
            font=("Arial", 11, "bold"), fg_color=warna_header, hover_color=GREEN_HOVER,
            text_color=CARD_WHITE, bg_color=BG_CREAM,
            width=110, height=36, corner_radius=18
        ).pack(side="left", padx=6)
    else:
        ctk.CTkButton(
            bar_button, text="Mengerti", command=popup.destroy,
            font=("Arial", 11, "bold"), fg_color=warna_header, hover_color=GREEN_HOVER,
            text_color=CARD_WHITE, bg_color=BG_CREAM,
            width=150, height=38, corner_radius=19
        ).pack()

# 1. BANK SOAL & MATERI SIBI & BISINDO (A-Z)
bank_soal_sibi = [
    {"file_gambar": "gambar/sibi/A.png", "jawaban_benar": "A", "pilihan": ["A", "B", "E", "S"], "petunjuk": "Kepalkan tangan, ibu jari berada di sisi telunjuk."},
    {"file_gambar": "gambar/sibi/B.png", "jawaban_benar": "B", "pilihan": ["D", "B", "F", "W"], "petunjuk": "Buka telapak, rapatkan empat jari, ibu jari ditekuk ke dalam."},
    {"file_gambar": "gambar/sibi/C.png", "jawaban_benar": "C", "pilihan": ["O", "U", "C", "G"], "petunjuk": "Semua jari melengkung membentuk setengah lingkaran seperti huruf C."},
    {"file_gambar": "gambar/sibi/D.png", "jawaban_benar": "D", "pilihan": ["I", "L", "D", "K"], "petunjuk": "Jari telunjuk lurus ke atas, jari lainnya melingkar menyentuh ibu jari."},
    {"file_gambar": "gambar/sibi/E.png", "jawaban_benar": "E", "pilihan": ["M", "N", "A", "E"], "petunjuk": "Keempat jari ditekuk ke bawah menyentuh ibu jari yang dilipat."},
    {"file_gambar": "gambar/sibi/F.png", "jawaban_benar": "F", "pilihan": ["F", "T", "H", "P"], "petunjuk": "Jari telunjuk dan ibu jari membentuk lingkaran, tiga jari lainnya lurus ke atas."},
    {"file_gambar": "gambar/sibi/G.png", "jawaban_benar": "G", "pilihan": ["G", "C", "S", "R"], "petunjuk": "Jari telunjuk lurus ke samping, ibu jari lurus ke atas, jari lainnya ditekuk."},
    {"file_gambar": "gambar/sibi/H.png", "jawaban_benar": "H", "pilihan": ["H", "J", "K", "L"], "petunjuk": "Jari telunjuk dan jari tengah lurus ke samping, jari lainnya ditekuk."},
    {"file_gambar": "gambar/sibi/I.png", "jawaban_benar": "I", "pilihan": ["I", "J", "K", "L"], "petunjuk": "Jari kelingking lurus ke atas, jari lainnya ditekuk."},
    {"file_gambar": "gambar/sibi/J.png", "jawaban_benar": "J", "pilihan": ["J", "I", "K", "L"], "petunjuk": "Jari kelingking digerakkan membentuk huruf J di udara, jari lainnya ditekuk."},
    {"file_gambar": "gambar/sibi/K.png", "jawaban_benar": "K", "pilihan": ["K", "H", "L", "M"], "petunjuk": "Jari telunjuk dan jari tengah lurus ke atas membentuk huruf V, ibu jari lurus ke samping."},
    {"file_gambar": "gambar/sibi/L.png", "jawaban_benar": "L", "pilihan": ["L", "T", "F", "P"], "petunjuk": "Jari telunjuk lurus ke atas, ibu jari lurus ke samping membentuk huruf L."},
    {"file_gambar": "gambar/sibi/M.png", "jawaban_benar": "M", "pilihan": ["M", "N", "O", "P"], "petunjuk": "Tiga jari ditekuk menutupi ibu jari, jari telunjuk dan jari tengah lurus ke atas."},
    {"file_gambar": "gambar/sibi/N.png", "jawaban_benar": "N", "pilihan": ["N", "M", "O", "P"], "petunjuk": "Dua jari ditekuk menutupi ibu jari, jari telunjuk dan jari tengah lurus ke atas."},
    {"file_gambar": "gambar/sibi/O.png", "jawaban_benar": "O", "pilihan": ["O", "C", "G", "Q"], "petunjuk": "Semua jari membentuk lingkaran seperti huruf O."},
    {"file_gambar": "gambar/sibi/P.png", "jawaban_benar": "P", "pilihan": ["P", "R", "S", "T"], "petunjuk": "Jari telunjuk dan jari tengah lurus ke bawah, ibu jari lurus ke samping, membentuk huruf P."},
    {"file_gambar": "gambar/sibi/Q.png", "jawaban_benar": "Q", "pilihan": ["Q", "G", "C", "O"], "petunjuk": "Jari telunjuk dan ibu jari membentuk lingkaran ke bawah, jari lainnya ditekuk."},
    {"file_gambar": "gambar/sibi/R.png", "jawaban_benar": "R", "pilihan": ["R", "K", "L", "M"], "petunjuk": "Jari telunjuk dan jari tengah bersilang, jari lainnya ditekuk."},
    {"file_gambar": "gambar/sibi/S.png", "jawaban_benar": "S", "pilihan": ["S", "A", "B", "C"], "petunjuk": "Tangan mengepal dengan ibu jari menempel di depan jari-jari, membentuk huruf S."},
    {"file_gambar": "gambar/sibi/T.png", "jawaban_benar": "T", "pilihan": ["T", "F", "H", "I"], "petunjuk": "Tangan mengepal dengan ibu jari menempel di antara jari telunjuk dan jari tengah."},
    {"file_gambar": "gambar/sibi/U.png", "jawaban_benar": "U", "pilihan": ["U", "V", "W", "X"], "petunjuk": "Jari telunjuk dan jari tengah lurus rapat ke atas membentuk huruf U."},
    {"file_gambar": "gambar/sibi/V.png", "jawaban_benar": "V", "pilihan": ["V", "U", "W", "X"], "petunjuk": "Jari telunjuk dan jari tengah lurus ke atas terbuka membentuk huruf V."},
    {"file_gambar": "gambar/sibi/W.png", "jawaban_benar": "W", "pilihan": ["W", "X", "Y", "Z"], "petunjuk": "Jari telunjuk, jari tengah, dan jari manis lurus ke atas membentuk huruf W."},
    {"file_gambar": "gambar/sibi/X.png", "jawaban_benar": "X", "pilihan": ["X", "Y", "Z", "A"], "petunjuk": "Jari telunjuk ditekuk seperti kait, jari lainnya mengepal."},
    {"file_gambar": "gambar/sibi/Y.png", "jawaban_benar": "Y", "pilihan": ["Y", "Z", "A", "B"], "petunjuk": "Ibu jari dan jari kelingking lurus terbuka, tiga jari tengah ditekuk."},
    {"file_gambar": "gambar/sibi/Z.png", "jawaban_benar": "Z", "pilihan": ["Z", "A", "B", "C"], "petunjuk": "Jari telunjuk menggores garis zig-zag membentuk huruf Z di udara."}
]

bank_soal_bisindo = [
    {"file_gambar": "gambar/bisindo/A.png", "jawaban_benar": "A", "pilihan": ["A", "B", "D", "K"], "petunjuk": "Ujung ibu jari dan telunjuk kedua tangan dipertemukan membentuk segitiga huruf A."},
    {"file_gambar": "gambar/bisindo/B.png", "jawaban_benar": "B", "pilihan": ["B", "P", "R", "D"], "petunjuk": "Jari telunjuk tangan kiri tegak, jari tangan kanan melengkung membentuk dua perut B."},
    {"file_gambar": "gambar/bisindo/C.png", "jawaban_benar": "C", "pilihan": ["C", "O", "G", "U"], "petunjuk": "Satu tangan melengkung membentuk setengah lingkaran huruf C."},
    {"file_gambar": "gambar/bisindo/D.png", "jawaban_benar": "D", "pilihan": ["D", "B", "P", "O"], "petunjuk": "Telunjuk kiri tegak, telunjuk dan ibu jari kanan melengkung menempel membentuk huruf D."},
    {"file_gambar": "gambar/bisindo/E.png", "jawaban_benar": "E", "pilihan": ["E", "F", "M", "N"], "petunjuk": "Tiga jari (telunjuk, tengah, manis) diarahkan ke samping menyerupai garis huruf E."},
    {"file_gambar": "gambar/bisindo/F.png", "jawaban_benar": "F", "pilihan": ["F", "E", "T", "H"], "petunjuk": "Telunjuk kiri tegak, telunjuk dan jari tengah kanan menyilang ke samping membentuk huruf F."},
    {"file_gambar": "gambar/bisindo/G.png", "jawaban_benar": "G", "pilihan": ["G", "C", "Q", "S"], "petunjuk": "Dua tangan mengepal ditumpuk atau membentuk lengkungan huruf G."},
    {"file_gambar": "gambar/bisindo/H.png", "jawaban_benar": "H", "pilihan": ["H", "N", "M", "K"], "petunjuk": "Dua jari telunjuk tegak sejajar dihubungkan oleh ibu jari di tengah membentuk huruf H."},
    {"file_gambar": "gambar/bisindo/I.png", "jawaban_benar": "I", "pilihan": ["I", "J", "L", "T"], "petunjuk": "Satu jari telunjuk (atau kelingking) tegak lurus ke atas."},
    {"file_gambar": "gambar/bisindo/J.png", "jawaban_benar": "J", "pilihan": ["J", "I", "U", "Y"], "petunjuk": "Jari telunjuk melengkung di bagian bawah menyerupai kail huruf J."},
    {"file_gambar": "gambar/bisindo/K.png", "jawaban_benar": "K", "pilihan": ["K", "R", "X", "Y"], "petunjuk": "Telunjuk kiri tegak, jari telunjuk dan tengah kanan menempel miring membentuk huruf K."},
    {"file_gambar": "gambar/bisindo/L.png", "jawaban_benar": "L", "pilihan": ["L", "T", "V", "J"], "petunjuk": "Ibu jari dan jari telunjuk satu tangan dibuka siku-siku membentuk huruf L."},
    {"file_gambar": "gambar/bisindo/M.png", "jawaban_benar": "M", "pilihan": ["M", "N", "W", "E"], "petunjuk": "Tiga jari tangan kanan (telunjuk, tengah, manis) ditempelkan ke telapak tangan kiri."},
    {"file_gambar": "gambar/bisindo/N.png", "jawaban_benar": "N", "pilihan": ["N", "M", "H", "U"], "petunjuk": "Dua jari tangan kanan (telunjuk dan tengah) ditempelkan ke telapak tangan kiri."},
    {"file_gambar": "gambar/bisindo/O.png", "jawaban_benar": "O", "pilihan": ["O", "C", "Q", "D"], "petunjuk": "Ibu jari dan jari telunjuk bertemu membentuk lingkaran penuh huruf O."},
    {"file_gambar": "gambar/bisindo/P.png", "jawaban_benar": "P", "pilihan": ["P", "B", "D", "R"], "petunjuk": "Telunjuk kiri tegak, ibu jari dan telunjuk kanan membentuk lengkungan di bagian atas."},
    {"file_gambar": "gambar/bisindo/Q.png", "jawaban_benar": "Q", "pilihan": ["Q", "O", "G", "C"], "petunjuk": "Tangan membentuk lingkaran O dengan jari telunjuk lain menyilang di bawahnya."},
    {"file_gambar": "gambar/bisindo/R.png", "jawaban_benar": "R", "pilihan": ["R", "P", "B", "K"], "petunjuk": "Telunjuk kiri tegak, jari kanan membentuk lengkungan atas dengan kaki miring."},
    {"file_gambar": "gambar/bisindo/S.png", "jawaban_benar": "S", "pilihan": ["S", "C", "Z", "G"], "petunjuk": "Kedua jari telunjuk/tangan melengkung berlawanan membentuk huruf S."},
    {"file_gambar": "gambar/bisindo/T.png", "jawaban_benar": "T", "pilihan": ["T", "F", "L", "I"], "petunjuk": "Telunjuk kiri tegak, telunjuk kanan diletakkan melintang di atasnya membentuk huruf T."},
    {"file_gambar": "gambar/bisindo/U.png", "jawaban_benar": "U", "pilihan": ["U", "V", "N", "W"], "petunjuk": "Ibu jari dan jari telunjuk melengkung ke atas menyerupai huruf U."},
    {"file_gambar": "gambar/bisindo/V.png", "jawaban_benar": "V", "pilihan": ["V", "U", "Y", "W"], "petunjuk": "Jari telunjuk dan jari tengah dibuka membentuk sudut lancip huruf V."},
    {"file_gambar": "gambar/bisindo/W.png", "jawaban_benar": "W", "pilihan": ["W", "M", "V", "U"], "petunjuk": "Dua tangan membentuk huruf V yang digabungkan menjadi huruf W."},
    {"file_gambar": "gambar/bisindo/X.png", "jawaban_benar": "X", "pilihan": ["X", "K", "Y", "Z"], "petunjuk": "Dua jari telunjuk disilangkan di tengah membentuk tanda silang X."},
    {"file_gambar": "gambar/bisindo/Y.png", "jawaban_benar": "Y", "pilihan": ["Y", "V", "X", "I"], "petunjuk": "Satu tangan membentuk huruf V, telunjuk tangan lain menempel di bawahnya."},
    {"file_gambar": "gambar/bisindo/Z.png", "jawaban_benar": "Z", "pilihan": ["Z", "S", "N", "X"], "petunjuk": "Jari telunjuk membentuk garis zig-zag huruf Z."}
]

# 2. CLASS MANAJER AKUN (OOP) & PENYIMPANAN DATA
class ManajerAkun:
    def __init__(self, nama_file="akun_user.json"):
        self.nama_file = nama_file
        self.database = self.muat_akun()

    def muat_akun(self):
        if os.path.exists(self.nama_file):
            try:
                with open(self.nama_file, "r") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        return data
            except Exception:
                pass
        return {}

    def simpan_akun(self):
        with open(self.nama_file, "w") as f:
            json.dump(self.database, f, indent=4)

    def hash_password(self, password):
        return hashlib.sha256(password.encode('utf-8')).hexdigest()

    def daftar_akun_baru(self, username, email, password):
        if email in self.database:
            return False
        self.database[email] = {
            "username": username,
            "password": self.hash_password(password)
        }
        self.simpan_akun()
        return True

    def verifikasi_login(self, email, password):
        if email in self.database and self.database[email]["password"] == self.hash_password(password):
            return self.database[email]["username"]
        return None


# Membuat objek dari class ManajerAkun
pengelola_akun = ManajerAkun("akun_user.json")
user_aktif = ""
username_aktif = ""

# Status pilihan bahasa & mode
bahasa_aktif = "SIBI"
bank_soal_aktif = bank_soal_sibi
jenis_mode = "Latihan"      # "Latihan" atau "Challenge"
level_challenge = 1         # 1, 2, atau 3
jumlah_soal_sesi = 10
batas_waktu_soal = 0        # 0 = tanpa timer

# Status materi & kuis
indeks_materi = 0
gambar_materi_aktif = None
soal_acak = []
indeks_soal = 0
skor = 0
gambar_aktif = None
sisa_waktu = 0
id_timer = None
id_jeda = None
sedang_pause = False


# 3. FUNGSI NAVIGASI HALAMAN, REGISTER, LOGIN & LOGOUT
def tampilkan_halaman(halaman_tujuan):
    batalkan_timer()
    semua_frame = [
        frame_awal,
        frame_register,
        frame_login,
        frame_home,
        frame_pilih_mode,
        frame_materi,
        main_container
    ]
    for frame in semua_frame:
        frame.pack_forget()
    halaman_tujuan.pack(expand=True, fill="both")

def proses_daftar():
    username = reg_username.get().strip()
    email = reg_email.get().strip()
    password = reg_password.get().strip()
    konfirmasi = reg_konfirmasi.get().strip()

    if not username or not email or not password or not konfirmasi:
        custom_popup("Data Belum Lengkap", "Semua kolom wajib diisi!", tipe="peringatan")
        return
    if "@" not in email or "." not in email:
        custom_popup("Format Email Tidak Valid", "Silakan masukkan email yang valid!", tipe="peringatan")
        return
    if len(password) < 8:
        custom_popup("Kata Sandi Pendek", "Kata sandi minimal harus terdiri dari 8 karakter!", tipe="peringatan")
        return
    if password != konfirmasi:
        custom_popup("Gagal", "Konfirmasi kata sandi tidak cocok!", tipe="error")
        return
    if not pengelola_akun.daftar_akun_baru(username, email, password):
        custom_popup("Gagal", "Email sudah terdaftar! Silakan masuk ke akun.", tipe="error")
        return

    custom_popup("Berhasil", f"Akun '{username}' berhasil dibuat! Silakan masuk.", tipe="sukses")

    reg_username.delete(0, tk.END)
    reg_email.delete(0, tk.END)
    reg_password.delete(0, tk.END)
    reg_konfirmasi.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_email.insert(0, email)
    entry_password.delete(0, tk.END)
    tampilkan_halaman(frame_login)

def cek_login():
    global user_aktif, username_aktif
    email_input = entry_email.get().strip()
    pass_input = entry_password.get().strip()

    if not email_input or not pass_input:
        custom_popup("Data Belum Lengkap", "Email dan kata sandi tidak boleh kosong!", tipe="peringatan")
    elif not pengelola_akun.database:
        custom_popup("Belum Ada Akun", "Belum ada akun terdaftar! Silakan buat akun baru terlebih dahulu.", tipe="error")
    else:
        nama_pengguna = pengelola_akun.verifikasi_login(email_input, pass_input)
        if nama_pengguna:
            user_aktif = email_input
            username_aktif = nama_pengguna
            label_sapa_user.config(text=f"Selamat belajar, {username_aktif}.")
            label_avatar_home.config(text=username_aktif[0].upper())
            tampilkan_halaman(frame_home)
        else:
            custom_popup("Gagal", "Email atau kata sandi salah!", tipe="error")

def proses_logout():
    def eksekusi_logout():
        global user_aktif, username_aktif
        batalkan_timer()
        user_aktif = ""
        username_aktif = ""
        entry_password.delete(0, tk.END)
        tampilkan_halaman(frame_awal)

    custom_popup(
        "Konfirmasi Logout",
        "Apakah kamu yakin akan keluar?",
        tipe="error",
        konfirmasi=True,
        aksi_ya=eksekusi_logout
    )


# 4. FUNGSI NAVIGASI BAHASA, MATERI & MODE
def pilih_bahasa(bahasa):
    global bahasa_aktif, bank_soal_aktif
    bahasa_aktif = bahasa

    if bahasa == "SIBI":
        bank_soal_aktif = bank_soal_sibi
        label_badge_kursus.config(text="S", bg=SAGE_GREEN)
        label_desc_kursus.config(text="Sistem Isyarat Bahasa Indonesia — Pelajari alfabet dasar dari A sampai Z.")
    else:
        bank_soal_aktif = bank_soal_bisindo
        label_badge_kursus.config(text="B", bg=SAND_BEIGE)
        label_desc_kursus.config(text="Bahasa Isyarat Indonesia — Pelajari alfabet dasar ekspresif dari A sampai Z.")

    btn_lanjut_banner.configure(text=f"Lanjutkan {bahasa_aktif}  ›")
    label_judul_mode.config(text=bahasa_aktif)
    tampilkan_halaman(frame_pilih_mode)

def buka_halaman_materi(mulai_dari=0):
    global indeks_materi
    indeks_materi = mulai_dari
    tampilkan_halaman(frame_materi)
    perbarui_tampilan_materi()

def perbarui_tampilan_materi():
    global gambar_materi_aktif
    total = len(bank_soal_aktif)
    item = bank_soal_aktif[indeks_materi]
    huruf = item["jawaban_benar"]

    label_sub_materi.config(text=f"{bahasa_aktif}  •  ALFABET DASAR ({indeks_materi + 1}/{total})")
    label_judul_huruf_materi.config(text=f'Isyarat huruf "{huruf}"')
    label_nomor_hint.config(text=f"{indeks_materi + 1}")
    label_teks_hint_materi.config(text=item["petunjuk"])

    progress_materi.set((indeks_materi + 1) / total)

    path_gambar = resource_path(item["file_gambar"])
    if os.path.exists(path_gambar):
        gambar_materi_aktif = tk.PhotoImage(file=path_gambar).subsample(2, 2)
        label_gambar_materi.config(image=gambar_materi_aktif, text="", width=0, height=0)
    else:
        label_gambar_materi.config(
            image="",
            text=f"🤟  {huruf}\n\n[Foto {item['file_gambar']}]",
            font=("Georgia", 28, "bold"),
            fg=GREEN_DARK,
            width=24,
            height=5
        )

    btn_materi_prev.configure(state="normal" if indeks_materi > 0 else "disabled")
    if indeks_materi == total - 1:
        btn_materi_next.configure(text="Mulai Latihan  →", command=lambda: mulai_sesi_belajar("Latihan"))
    else:
        btn_materi_next.configure(text="Berikutnya  →", command=materi_berikutnya)

def materi_sebelumnya():
    global indeks_materi
    if indeks_materi > 0:
        indeks_materi -= 1
        perbarui_tampilan_materi()

def materi_berikutnya():
    global indeks_materi
    if indeks_materi < len(bank_soal_aktif) - 1:
        indeks_materi += 1
        perbarui_tampilan_materi()

def mulai_sesi_belajar(mode, level=0):
    global jenis_mode, level_challenge, jumlah_soal_sesi, batas_waktu_soal
    jenis_mode = mode
    level_challenge = level

    if mode == "Latihan":
        jumlah_soal_sesi = 10
        batas_waktu_soal = 0
        label_badge_kuis.config(text=f"✦ LATIHAN {bahasa_aktif}")
    else:
        if level == 1:
            batas_waktu_soal = 8
            jumlah_soal_sesi = 10
        elif level == 2:
            batas_waktu_soal = 5
            jumlah_soal_sesi = 15
        elif level == 3:
            batas_waktu_soal = 3
            jumlah_soal_sesi = 20
        label_badge_kuis.config(text=f"⚡ CHALLENGE {bahasa_aktif}  •  LEVEL {level}")

    tampilkan_halaman(main_container)
    mulai_game()


# 5. FUNGSI LOGIKA KUIS, TIMER, PAUSE & SKIP
def batalkan_timer():
    global id_timer, id_jeda
    if id_timer is not None:
        root.after_cancel(id_timer)
        id_timer = None
    if id_jeda is not None:
        root.after_cancel(id_jeda)
        id_jeda = None

def mulai_game():
    global soal_acak, indeks_soal, skor, sedang_pause
    batalkan_timer()
    sedang_pause = False
    skor = 0
    indeks_soal = 0

    soal_acak = random.sample(bank_soal_aktif, jumlah_soal_sesi)

    btn_pause.configure(state="normal")
    btn_skip.configure(state="normal")
    btn_petunjuk.configure(state="normal")

    tampilkan_soal()

def tampilkan_soal():
    global gambar_aktif, sisa_waktu, sedang_pause
    batalkan_timer()
    sedang_pause = False

    if indeks_soal >= len(soal_acak):
        selesai_game()
        return

    data = soal_acak[indeks_soal]

    card_soal_gambar.pack(pady=(8, 12))
    frame_tombol.pack(pady=6)

    progress_kuis.set((indeks_soal + 1) / len(soal_acak))
    label_progress_kuis.config(text=f"{indeks_soal + 1}/{len(soal_acak)}   |   Skor: {skor}")

    if jenis_mode == "Challenge":
        sisa_waktu = batas_waktu_soal
        label_timer.config(text=f"⏳ {sisa_waktu} detik tersisa")
        label_timer.pack(pady=(0, 6))
    else:
        label_timer.pack_forget()

    label_judul_tanya.config(text="Isyarat apakah ini?")
    label_sub_tanya.config(text="Pilih jawaban yang paling tepat.")
    label_feedback.config(text="", bg=BG_CREAM)

    path_gambar = resource_path(data["file_gambar"])
    if os.path.exists(path_gambar):
        gambar_aktif = tk.PhotoImage(file=path_gambar).subsample(3, 3)
        label_gambar.config(image=gambar_aktif, text="", width=0, height=0)
    else:
        label_gambar.config(
            image="",
            text=f"🤟\n[Gambar {data['file_gambar']}]",
            font=("Arial", 16, "bold"),
            fg=CARD_WHITE,
            width=28,
            height=6
        )

    opsi = data["pilihan"].copy()
    random.shuffle(opsi)
    abjad_pilihan = ["A", "B", "C", "D"]

    for i in range(4):
        huruf_opsi = opsi[i]
        tombol_pilihan[i].configure(
            state="normal",
            text=f"  [{abjad_pilihan[i]}]   Huruf {huruf_opsi}",
            fg_color=CARD_WHITE,
            border_color=BORDER_SOFT,
            text_color=TEXT_DARK,
            command=lambda h=huruf_opsi, idx=i: cek_jawaban(h, idx)
        )

    if jenis_mode == "Challenge":
        jalankan_timer()

def jalankan_timer():
    global sisa_waktu, id_timer, indeks_soal
    if sedang_pause:
        return

    if sisa_waktu > 0:
        label_timer.config(text=f"⏳ {sisa_waktu} detik tersisa")
        sisa_waktu -= 1
        id_timer = root.after(1000, jalankan_timer)
    else:
        label_timer.config(text="⌛ Waktu Habis!")
        for btn in tombol_pilihan:
            btn.configure(state="disabled")
        jawaban_benar = soal_acak[indeks_soal]["jawaban_benar"]
        label_feedback.config(text=f"⌛ Waktu habis! Jawaban yang benar adalah huruf {jawaban_benar}.", fg="#9E2A2B", bg="#FDECEA")
        indeks_soal += 1
        global id_jeda
        id_jeda = root.after(1100, tampilkan_soal)

def cek_jawaban(jawaban_user, idx_tombol):
    global indeks_soal, skor, id_jeda
    batalkan_timer()

    for btn in tombol_pilihan:
        btn.configure(state="disabled")

    jawaban_benar = soal_acak[indeks_soal]["jawaban_benar"]

    if jawaban_user == jawaban_benar:
        skor += 10
        bunyikan_suara_benar()
        tombol_pilihan[idx_tombol].configure(fg_color="#E6F2EA", border_color=GREEN_DARK, text_color=GREEN_DARK)
        label_feedback.config(text=f"✓ Tepat sekali! Gerakan tersebut adalah huruf {jawaban_benar}.", fg=GREEN_DARK, bg="#E6F2EA")
    else:
        tombol_pilihan[idx_tombol].configure(fg_color="#FDECEA", border_color="#9E2A2B", text_color="#9E2A2B")
        label_feedback.config(text=f"✕ Belum tepat. Jawaban yang benar adalah huruf {jawaban_benar}.", fg="#9E2A2B", bg="#FDECEA")

    indeks_soal += 1
    id_jeda = root.after(1000, tampilkan_soal)

def skip_soal():
    global indeks_soal, id_jeda
    if indeks_soal < len(soal_acak):
        batalkan_timer()
        for btn in tombol_pilihan:
            btn.configure(state="disabled")
        jawaban_benar = soal_acak[indeks_soal]["jawaban_benar"]
        label_feedback.config(text=f"⏭ Soal dilewati. Jawaban yang benar adalah huruf {jawaban_benar}.", fg=ACCENT_ORANGE, bg="#FFF3E0")
        indeks_soal += 1
        id_jeda = root.after(900, tampilkan_soal)

def buka_popup_pause():
    global sedang_pause
    if indeks_soal >= len(soal_acak):
        return

    sedang_pause = True
    batalkan_timer()

    card_soal_gambar.pack_forget()
    frame_tombol.pack_forget()
    label_judul_tanya.config(text="Permainan Dijeda")
    label_sub_tanya.config(text="Soal dan pilihan jawaban disembunyikan sementara.")
    label_feedback.config(text="", bg=BG_CREAM)

    popup = tk.Toplevel(root)
    popup.title("Hisyara - Dijeda")
    popup.geometry("410x250")
    popup.configure(bg=BG_CREAM)
    popup.resizable(False, False)
    popup.transient(root)
    popup.grab_set()

    root.update_idletasks()
    x = root.winfo_x() + (root.winfo_width() // 2) - 205
    y = root.winfo_y() + (root.winfo_height() // 2) - 125
    popup.geometry(f"+{x}+{y}")

    header_pause = tk.Frame(popup, bg=ACCENT_ORANGE, height=54)
    header_pause.pack(fill="x")
    header_pause.pack_propagate(False)
    tk.Label(
        header_pause, text="⏸️  Permainan Dijeda",
        font=("Georgia", 13, "bold"), bg=ACCENT_ORANGE, fg=CARD_WHITE
    ).pack(side="left", padx=16, pady=12)

    body_pause = tk.Frame(popup, bg=BG_CREAM, padx=24, pady=18)
    body_pause.pack(expand=True, fill="both")

    tk.Label(
        body_pause, text="Soal dan opsi jawaban ditutup sementara.\nTekan tombol di bawah untuk melanjutkan.",
        font=("Arial", 10), bg=BG_CREAM, fg=TEXT_DARK,
        wraplength=355, justify="center"
    ).pack(expand=True)

    def lanjutkan_game():
        global sedang_pause
        sedang_pause = False
        popup.destroy()

        card_soal_gambar.pack(pady=(8, 12), before=label_feedback)
        frame_tombol.pack(pady=6, before=label_feedback)
        label_judul_tanya.config(text="Isyarat apakah ini?")
        label_sub_tanya.config(text="Pilih jawaban yang paling tepat.")

        if jenis_mode == "Challenge":
            jalankan_timer()

    ctk.CTkButton(
        body_pause, text="Lanjutkan Bermain  →", command=lanjutkan_game,
        font=("Arial", 12, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
        text_color=CARD_WHITE, bg_color=BG_CREAM, width=220, height=40, corner_radius=20
    ).pack(pady=(8, 0))

    popup.protocol("WM_DELETE_WINDOW", lanjutkan_game)

def tampilkan_petunjuk():
    if indeks_soal < len(soal_acak):
        teks_hint = soal_acak[indeks_soal]["petunjuk"]
        custom_popup(f"Petunjuk Gerakan ({bahasa_aktif})", teks_hint, tipe="petunjuk")

def selesai_game():
    batalkan_timer()
    label_timer.pack_forget()
    btn_pause.configure(state="disabled")
    btn_skip.configure(state="disabled")
    btn_petunjuk.configure(state="disabled")

    skor_maksimal = len(soal_acak) * 10
    detail_mode = f"{bahasa_aktif} - {jenis_mode}" if jenis_mode == "Latihan" else f"{bahasa_aktif} - Challenge Lv.{level_challenge}"

    label_judul_tanya.config(text=f"Sesi Selesai, {username_aktif}!")
    label_sub_tanya.config(text=f"Mode: {detail_mode}")
    label_gambar.config(
        image="",
        text=f"🏆  Skor Akhir Kamu\n\n{skor} / {skor_maksimal}",
        font=("Georgia", 20, "bold"),
        fg=CARD_WHITE,
        width=28,
        height=6
    )
    label_feedback.config(text="Tekan 'Restart' untuk mengulang atau 'Kembali' untuk memilih mode lain.", fg=GREEN_DARK, bg="#E6F2EA")

    for btn in tombol_pilihan:
        btn.configure(state="disabled", text="-", fg_color=CARD_WHITE)


# 6. MEMBANGUN TAMPILAN GUI (GAYA FIGMA ISYARA)
root = tk.Tk()
root.title("Hisyara — Aplikasi Belajar Bahasa Isyarat")
root.geometry("980x740")
root.resizable(True, True)
root.configure(bg=BG_CREAM)


# HALAMAN 0: TAMPILAN AWAL
frame_awal = tk.Frame(root, bg=BG_CREAM)
frame_awal.pack(expand=True, fill="both")

# Panel Kiri
panel_kiri_awal = tk.Frame(frame_awal, bg=GREEN_DARK, padx=45, pady=45)
panel_kiri_awal.place(relx=0, rely=0, relwidth=0.48, relheight=1)

bar_logo = tk.Frame(panel_kiri_awal, bg=GREEN_DARK)
bar_logo.pack(anchor="w")

tk.Label(
    bar_logo, text="H", font=("Georgia", 13, "bold"),
    bg="#356146", fg=CARD_WHITE, width=3, height=1
).pack(side="left", padx=(0, 10))
tk.Label(
    bar_logo, text="Hisyara", font=("Georgia", 15, "bold"),
    bg=GREEN_DARK, fg=CARD_WHITE
).pack(side="left")

lingkaran_ikon = tk.Frame(panel_kiri_awal, bg="#2B563B", padx=35, pady=35)
lingkaran_ikon.pack(expand=True)
tk.Label(lingkaran_ikon, text="✋", font=("Arial", 54), bg="#2B563B").pack()

tk.Label(
    panel_kiri_awal, text="Bahasa menyatukan,\nisyarat menghubungkan.",
    font=("Georgia", 22, "bold"), bg=GREEN_DARK, fg=CARD_WHITE, justify="left"
).pack(anchor="w", pady=(0, 10))

tk.Label(
    panel_kiri_awal, text="Satu langkah kecil hari ini, membuka lebih banyak\npercakapan esok hari.",
    font=("Arial", 10), bg=GREEN_DARK, fg="#B8CEC0", justify="left"
).pack(anchor="w")

# Panel Kanan
panel_kanan_awal = tk.Frame(frame_awal, bg=BG_CREAM, padx=50)
panel_kanan_awal.place(relx=0.48, rely=0, relwidth=0.52, relheight=1)

konten_kanan_awal = tk.Frame(panel_kanan_awal, bg=BG_CREAM)
konten_kanan_awal.pack(expand=True)

tk.Label(
    konten_kanan_awal, text="SELAMAT DATANG",
    font=("Arial", 9, "bold"), bg=BG_CREAM, fg=TEXT_MUTED
).pack(anchor="w", pady=(0, 8))

tk.Label(
    konten_kanan_awal, text="Mulai\nperjalananmu\nbersama Hisyara.",
    font=("Georgia", 28, "bold"), bg=BG_CREAM, fg=TEXT_DARK, justify="left"
).pack(anchor="w", pady=(0, 12))

tk.Label(
    konten_kanan_awal, text="Pilih cara untuk melanjutkan ke ruang belajar.",
    font=("Arial", 11), bg=BG_CREAM, fg=TEXT_MUTED
).pack(anchor="w", pady=(0, 28))

ctk.CTkButton(
    konten_kanan_awal, text="Masuk ke akun          →",
    command=lambda: tampilkan_halaman(frame_login),
    font=("Arial", 13, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=BG_CREAM, width=320, height=48, corner_radius=24
).pack(pady=(0, 12))

ctk.CTkButton(
    konten_kanan_awal, text="Buat akun baru",
    command=lambda: tampilkan_halaman(frame_register),
    font=("Arial", 13, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
    text_color=TEXT_DARK, bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=320, height=48, corner_radius=24
).pack()


# HALAMAN 1: REGISTRASI (BUAT AKUNMU)
frame_register = tk.Frame(root, bg=BG_CREAM, padx=40, pady=25)

top_reg = tk.Frame(frame_register, bg=BG_CREAM)
top_reg.pack(fill="x")
ctk.CTkButton(
    top_reg, text="←", command=lambda: tampilkan_halaman(frame_awal),
    font=("Arial", 15, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
    text_color=TEXT_DARK, bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=38, height=38, corner_radius=19
).pack(side="left")

form_reg_box = tk.Frame(frame_register, bg=BG_CREAM)
form_reg_box.pack(expand=True)

tk.Label(
    form_reg_box, text="LANGKAH PERTAMA",
    font=("Arial", 9, "bold"), bg=BG_CREAM, fg=TEXT_MUTED
).pack(anchor="w", pady=(0, 6))

tk.Label(
    form_reg_box, text="Buat akunmu.",
    font=("Georgia", 26, "bold"), bg=BG_CREAM, fg=TEXT_DARK
).pack(anchor="w", pady=(0, 4))

tk.Label(
    form_reg_box, text="Mulai belajar bahasa isyarat secara menyenangkan.",
    font=("Arial", 11), bg=BG_CREAM, fg=TEXT_MUTED
).pack(anchor="w", pady=(0, 20))

tk.Label(form_reg_box, text="Nama lengkap / Username", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_DARK).pack(anchor="w")
reg_username = ctk.CTkEntry(
    form_reg_box, placeholder_text="Nama kamu", font=("Arial", 12),
    fg_color=CARD_WHITE, border_color=BORDER_SOFT, text_color=TEXT_DARK, bg_color=BG_CREAM,
    width=360, height=42, corner_radius=12
)
reg_username.pack(pady=(4, 12))

tk.Label(form_reg_box, text="Email", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_DARK).pack(anchor="w")
reg_email = ctk.CTkEntry(
    form_reg_box, placeholder_text="nama@email.com", font=("Arial", 12),
    fg_color=CARD_WHITE, border_color=BORDER_SOFT, text_color=TEXT_DARK, bg_color=BG_CREAM,
    width=360, height=42, corner_radius=12
)
reg_email.pack(pady=(4, 12))

tk.Label(form_reg_box, text="Kata sandi", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_DARK).pack(anchor="w")
reg_password = ctk.CTkEntry(
    form_reg_box, placeholder_text="Minimal 8 karakter", show="*", font=("Arial", 12),
    fg_color=CARD_WHITE, border_color=BORDER_SOFT, text_color=TEXT_DARK, bg_color=BG_CREAM,
    width=360, height=42, corner_radius=12
)
reg_password.pack(pady=(4, 12))

tk.Label(form_reg_box, text="Konfirmasi kata sandi", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_DARK).pack(anchor="w")
reg_konfirmasi = ctk.CTkEntry(
    form_reg_box, placeholder_text="Ulangi kata sandi", show="*", font=("Arial", 12),
    fg_color=CARD_WHITE, border_color=BORDER_SOFT, text_color=TEXT_DARK, bg_color=BG_CREAM,
    width=360, height=42, corner_radius=12
)
reg_konfirmasi.pack(pady=(4, 20))

ctk.CTkButton(
    form_reg_box, text="Daftar sekarang          →", command=proses_daftar,
    font=("Arial", 13, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=BG_CREAM, width=360, height=46, corner_radius=23
).pack(pady=(0, 12))

ctk.CTkButton(
    form_reg_box, text="Sudah punya akun? Masuk", command=lambda: tampilkan_halaman(frame_login),
    font=("Arial", 11, "bold"), fg_color="transparent", hover_color="#EFECE4",
    text_color=GREEN_DARK, bg_color=BG_CREAM, width=360, height=32
).pack()


# HALAMAN 2: LAYAR LOG IN
frame_login = tk.Frame(root, bg=BG_CREAM, padx=40, pady=25)

top_log = tk.Frame(frame_login, bg=BG_CREAM)
top_log.pack(fill="x")
ctk.CTkButton(
    top_log, text="←", command=lambda: tampilkan_halaman(frame_awal),
    font=("Arial", 15, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
    text_color=TEXT_DARK, bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=38, height=38, corner_radius=19
).pack(side="left")

form_log_box = tk.Frame(frame_login, bg=BG_CREAM)
form_log_box.pack(expand=True)

tk.Label(
    form_log_box, text="SELAMAT DATANG KEMBALI",
    font=("Arial", 9, "bold"), bg=BG_CREAM, fg=TEXT_MUTED
).pack(anchor="w", pady=(0, 6))

tk.Label(
    form_log_box, text="Masuk ke akunmu.",
    font=("Georgia", 26, "bold"), bg=BG_CREAM, fg=TEXT_DARK
).pack(anchor="w", pady=(0, 4))

tk.Label(
    form_log_box, text="Lanjutkan progres belajar bahasa isyaratmu.",
    font=("Arial", 11), bg=BG_CREAM, fg=TEXT_MUTED
).pack(anchor="w", pady=(0, 22))

tk.Label(form_log_box, text="Email", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_DARK).pack(anchor="w")
entry_email = ctk.CTkEntry(
    form_log_box, placeholder_text="nama@email.com", font=("Arial", 12),
    fg_color=CARD_WHITE, border_color=BORDER_SOFT, text_color=TEXT_DARK, bg_color=BG_CREAM,
    width=360, height=44, corner_radius=12
)
entry_email.pack(pady=(4, 14))

tk.Label(form_log_box, text="Kata sandi", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_DARK).pack(anchor="w")
entry_password = ctk.CTkEntry(
    form_log_box, placeholder_text="Masukkan kata sandi", show="*", font=("Arial", 12),
    fg_color=CARD_WHITE, border_color=BORDER_SOFT, text_color=TEXT_DARK, bg_color=BG_CREAM,
    width=360, height=44, corner_radius=12
)
entry_password.pack(pady=(4, 24))

ctk.CTkButton(
    form_log_box, text="Masuk ke akun          →", command=cek_login,
    font=("Arial", 13, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=BG_CREAM, width=360, height=46, corner_radius=23
).pack(pady=(0, 12))

ctk.CTkButton(
    form_log_box, text="Belum punya akun? Buat akun baru", command=lambda: tampilkan_halaman(frame_register),
    font=("Arial", 11, "bold"), fg_color="transparent", hover_color="#EFECE4",
    text_color=GREEN_DARK, bg_color=BG_CREAM, width=360, height=32
).pack()


# HALAMAN 3: LAYAR HOME ("MAU BELAJAR APA?")
frame_home = tk.Frame(root, bg=BG_CREAM, padx=50, pady=25)

header_home = tk.Frame(frame_home, bg=BG_CREAM)
header_home.pack(fill="x", pady=(0, 20))

brand_home = tk.Frame(header_home, bg=BG_CREAM)
brand_home.pack(side="left")
tk.Label(brand_home, text="H", font=("Georgia", 12, "bold"), bg=GREEN_DARK, fg=CARD_WHITE, width=3).pack(side="left", padx=(0, 8))
tk.Label(brand_home, text="Hisyara", font=("Georgia", 14, "bold"), bg=BG_CREAM, fg=TEXT_DARK).pack(side="left")

kanan_header_home = tk.Frame(header_home, bg=BG_CREAM)
kanan_header_home.pack(side="right")

label_avatar_home = tk.Label(
    kanan_header_home, text="U", font=("Arial", 11, "bold"),
    bg=SAND_BEIGE, fg=TEXT_DARK, width=3, height=1
)
label_avatar_home.pack(side="left", padx=(0, 10))

ctk.CTkButton(
    kanan_header_home, text="Log Out", command=proses_logout,
    font=("Arial", 11, "bold"), fg_color=CARD_WHITE, hover_color="#FDECEA",
    text_color="#B71C1C", bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=90, height=32, corner_radius=16
).pack(side="left")

label_sapa_user = tk.Label(
    frame_home, text="Selamat belajar!",
    font=("Georgia", 24, "bold"), bg=BG_CREAM, fg=TEXT_DARK, anchor="w"
)
label_sapa_user.pack(fill="x", pady=(0, 18))

banner_home = tk.Frame(frame_home, bg=GREEN_DARK, padx=30, pady=24)
banner_home.pack(fill="x", pady=(0, 25))

kiri_banner = tk.Frame(banner_home, bg=GREEN_DARK)
kiri_banner.pack(side="left", fill="y")

tk.Label(kiri_banner, text="LANJUTKAN BELAJAR", font=("Arial", 9, "bold"), bg=GREEN_DARK, fg="#A7BC9B").pack(anchor="w")
tk.Label(kiri_banner, text="Alfabet Dasar (A - Z)", font=("Georgia", 20, "bold"), bg=GREEN_DARK, fg=CARD_WHITE).pack(anchor="w", pady=(4, 4))
tk.Label(kiri_banner, text="Kuasai 26 huruf dasar isyarat tangan untuk pemula.", font=("Arial", 10), bg=GREEN_DARK, fg="#D4E2D9").pack(anchor="w", pady=(0, 14))

btn_lanjut_banner = ctk.CTkButton(
    kiri_banner, text="Lanjutkan SIBI  ›", command=lambda: pilih_bahasa(bahasa_aktif),
    font=("Arial", 11, "bold"), fg_color="#2D5A3E", hover_color="#3A704E",
    text_color=CARD_WHITE, bg_color=GREEN_DARK, width=155, height=34, corner_radius=17
)
btn_lanjut_banner.pack(anchor="w")

tk.Label(banner_home, text="✋", font=("Arial", 46), bg=GREEN_DARK).pack(side="right", padx=15)

tk.Label(frame_home, text="PILIH JALURMU", font=("Arial", 9, "bold"), bg=BG_CREAM, fg=TEXT_MUTED, anchor="w").pack(fill="x")
tk.Label(frame_home, text="Mau belajar apa?", font=("Georgia", 20, "bold"), bg=BG_CREAM, fg=TEXT_DARK, anchor="w").pack(fill="x", pady=(2, 14))

grid_jalur = tk.Frame(frame_home, bg=BG_CREAM)
grid_jalur.pack(fill="both", expand=True)
grid_jalur.grid_columnconfigure(0, weight=1)
grid_jalur.grid_columnconfigure(1, weight=1)

kartu_sibi = tk.Frame(grid_jalur, bg=SAGE_GREEN, padx=26, pady=24)
kartu_sibi.grid(row=0, column=0, padx=(0, 12), sticky="nsew")

tk.Label(kartu_sibi, text="A", font=("Georgia", 18, "bold"), bg=CARD_WHITE, fg=TEXT_DARK, width=3, height=1).pack(anchor="w", pady=(0, 18))
tk.Label(kartu_sibi, text="SISTEM ISYARAT BAHASA INDONESIA", font=("Arial", 8, "bold"), bg=SAGE_GREEN, fg=GREEN_DARK).pack(anchor="w")
tk.Label(kartu_sibi, text="SIBI", font=("Georgia", 24, "bold"), bg=SAGE_GREEN, fg=TEXT_DARK).pack(anchor="w", pady=(2, 4))
tk.Label(kartu_sibi, text="Struktur baku dan sistematis.", font=("Arial", 10), bg=SAGE_GREEN, fg=TEXT_DARK).pack(anchor="w", pady=(0, 16))
ctk.CTkButton(
    kartu_sibi, text="Pilih SIBI  →", command=lambda: pilih_bahasa("SIBI"),
    font=("Arial", 12, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=SAGE_GREEN, width=140, height=38, corner_radius=19
).pack(anchor="w")

kartu_bisindo = tk.Frame(grid_jalur, bg=SAND_BEIGE, padx=26, pady=24)
kartu_bisindo.grid(row=0, column=1, padx=(12, 0), sticky="nsew")

tk.Label(kartu_bisindo, text="B", font=("Georgia", 18, "bold"), bg=CARD_WHITE, fg=TEXT_DARK, width=3, height=1).pack(anchor="w", pady=(0, 18))
tk.Label(kartu_bisindo, text="BAHASA ISYARAT INDONESIA", font=("Arial", 8, "bold"), bg=SAND_BEIGE, fg="#6E5D3B").pack(anchor="w")
tk.Label(kartu_bisindo, text="BISINDO", font=("Georgia", 24, "bold"), bg=SAND_BEIGE, fg=TEXT_DARK).pack(anchor="w", pady=(2, 4))
tk.Label(kartu_bisindo, text="Ekspresif dan digunakan sehari-hari.", font=("Arial", 10), bg=SAND_BEIGE, fg=TEXT_DARK).pack(anchor="w", pady=(0, 16))
ctk.CTkButton(
    kartu_bisindo, text="Pilih BISINDO  →", command=lambda: pilih_bahasa("BISINDO"),
    font=("Arial", 12, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=SAND_BEIGE, width=155, height=38, corner_radius=19
).pack(anchor="w")


# HALAMAN 4: PILIH MODE BELAJAR (MATERI / LATIHAN / CHALLENGE 3 LEVEL)
frame_pilih_mode = tk.Frame(root, bg=BG_CREAM, padx=50, pady=25)

top_mode = tk.Frame(frame_pilih_mode, bg=BG_CREAM)
top_mode.pack(fill="x", pady=(0, 15))

ctk.CTkButton(
    top_mode, text="←  Kembali ke Home", command=lambda: tampilkan_halaman(frame_home),
    font=("Arial", 11, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
    text_color=TEXT_DARK, bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=155, height=36, corner_radius=18
).pack(side="left")

tk.Label(
    top_mode, text="Pemula", font=("Arial", 10, "bold"),
    bg=CARD_WHITE, fg=TEXT_MUTED, padx=14, pady=6
).pack(side="right")

header_kursus = tk.Frame(frame_pilih_mode, bg=BG_CREAM)
header_kursus.pack(fill="x", pady=(0, 20))

label_badge_kursus = tk.Label(
    header_kursus, text="S", font=("Georgia", 22, "bold"),
    bg=SAGE_GREEN, fg=TEXT_DARK, width=3, height=1
)
label_badge_kursus.pack(side="left", padx=(0, 16))

info_kursus = tk.Frame(header_kursus, bg=BG_CREAM)
info_kursus.pack(side="left")
tk.Label(info_kursus, text="KURSUS PEMULA", font=("Arial", 9, "bold"), bg=BG_CREAM, fg=TEXT_MUTED).pack(anchor="w")
label_judul_mode = tk.Label(info_kursus, text="SIBI", font=("Georgia", 24, "bold"), bg=BG_CREAM, fg=TEXT_DARK)
label_judul_mode.pack(anchor="w")
label_desc_kursus = tk.Label(info_kursus, text="Pelajari alfabet dasar dari A sampai Z.", font=("Arial", 10), bg=BG_CREAM, fg=TEXT_MUTED)
label_desc_kursus.pack(anchor="w")

grid_mode_utama = tk.Frame(frame_pilih_mode, bg=BG_CREAM)
grid_mode_utama.pack(fill="x", pady=(0, 18))
grid_mode_utama.grid_columnconfigure(0, weight=1)
grid_mode_utama.grid_columnconfigure(1, weight=1)

kartu_materi = tk.Frame(grid_mode_utama, bg=SAGE_GREEN, padx=24, pady=20)
kartu_materi.grid(row=0, column=0, padx=(0, 10), sticky="nsew")

tk.Label(kartu_materi, text="01  •  MATERI", font=("Arial", 9, "bold"), bg=CARD_WHITE, fg=TEXT_DARK, padx=8, pady=3).pack(anchor="w")
tk.Label(kartu_materi, text="A - Z", font=("Georgia", 26, "bold"), bg=SAGE_GREEN, fg=GREEN_DARK).pack(pady=14)
tk.Label(kartu_materi, text="Pengenalan Alfabet", font=("Georgia", 16, "bold"), bg=SAGE_GREEN, fg=TEXT_DARK).pack(anchor="w")
tk.Label(kartu_materi, text="Pelajari foto contoh abjad A-Z & artinya.", font=("Arial", 10), bg=SAGE_GREEN, fg=TEXT_DARK).pack(anchor="w", pady=(2, 12))
ctk.CTkButton(
    kartu_materi, text="Buka Materi  →", command=lambda: buka_halaman_materi(0),
    font=("Arial", 12, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=SAGE_GREEN, width=150, height=36, corner_radius=18
).pack(anchor="w")

kartu_latihan = tk.Frame(grid_mode_utama, bg=SAND_BEIGE, padx=24, pady=20)
kartu_latihan.grid(row=0, column=1, padx=(10, 0), sticky="nsew")

tk.Label(kartu_latihan, text="02  •  LATIHAN", font=("Arial", 9, "bold"), bg=CARD_WHITE, fg=TEXT_DARK, padx=8, pady=3).pack(anchor="w")
tk.Label(kartu_latihan, text="[A]  [B]  [C]  [D]", font=("Georgia", 18, "bold"), bg=SAND_BEIGE, fg=TEXT_DARK).pack(pady=18)
tk.Label(kartu_latihan, text="Soal Latihan Alfabet", font=("Georgia", 16, "bold"), bg=SAND_BEIGE, fg=TEXT_DARK).pack(anchor="w")
tk.Label(kartu_latihan, text="10 soal acak santai tanpa batas waktu.", font=("Arial", 10), bg=SAND_BEIGE, fg=TEXT_DARK).pack(anchor="w", pady=(2, 12))
ctk.CTkButton(
    kartu_latihan, text="Mulai Latihan  →", command=lambda: mulai_sesi_belajar("Latihan"),
    font=("Arial", 12, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=SAND_BEIGE, width=150, height=36, corner_radius=18
).pack(anchor="w")

box_challenge = tk.Frame(frame_pilih_mode, bg=CARD_WHITE, padx=24, pady=18, bd=1, relief="solid")
box_challenge.pack(fill="x")

tk.Label(box_challenge, text="⚡ MODE CHALLENGE — UJI KECEPATAN WAKTU", font=("Arial", 10, "bold"), bg=CARD_WHITE, fg=ACCENT_ORANGE).pack(anchor="w")
tk.Label(box_challenge, text="Semakin tinggi level, semakin cepat waktu menjawab tiap soal.", font=("Arial", 10), bg=CARD_WHITE, fg=TEXT_MUTED).pack(anchor="w", pady=(2, 12))

row_level = tk.Frame(box_challenge, bg=CARD_WHITE)
row_level.pack(fill="x")
row_level.grid_columnconfigure((0, 1, 2), weight=1)

ctk.CTkButton(
    row_level, text="Level 1 (Pemula)\n10 Soal  •  8 Detik/soal",
    command=lambda: mulai_sesi_belajar("Challenge", level=1),
    font=("Arial", 11, "bold"), fg_color=SAGE_GREEN, hover_color="#93AB86",
    text_color=TEXT_DARK, bg_color=CARD_WHITE, height=54, corner_radius=14
).grid(row=0, column=0, padx=(0, 8), sticky="ew")

ctk.CTkButton(
    row_level, text="Level 2 (Menengah)\n15 Soal  •  5 Detik/soal",
    command=lambda: mulai_sesi_belajar("Challenge", level=2),
    font=("Arial", 11, "bold"), fg_color=SAND_BEIGE, hover_color="#CFC1A3",
    text_color=TEXT_DARK, bg_color=CARD_WHITE, height=54, corner_radius=14
).grid(row=0, column=1, padx=4, sticky="ew")

ctk.CTkButton(
    row_level, text="Level 3 (Cepat)\n20 Soal  •  3 Detik/soal",
    command=lambda: mulai_sesi_belajar("Challenge", level=3),
    font=("Arial", 11, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=CARD_WHITE, height=54, corner_radius=14
).grid(row=0, column=2, padx=(8, 0), sticky="ew")


# HALAMAN 5: LAYAR MATERI
frame_materi = tk.Frame(root, bg=BG_CREAM, padx=50, pady=25)

top_materi = tk.Frame(frame_materi, bg=BG_CREAM)
top_materi.pack(fill="x", pady=(0, 15))

ctk.CTkButton(
    top_materi, text="←  Kembali", command=lambda: tampilkan_halaman(frame_pilih_mode),
    font=("Arial", 11, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
    text_color=TEXT_DARK, bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=115, height=36, corner_radius=18
).pack(side="left")

progress_materi = ctk.CTkProgressBar(top_materi, width=420, height=8, progress_color=ACCENT_ORANGE, fg_color=BORDER_SOFT)
progress_materi.pack(side="left", expand=True, padx=20)
progress_materi.set(1 / 26)

label_sub_materi = tk.Label(top_materi, text="SIBI  •  ALFABET DASAR (1/26)", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_MUTED)
label_sub_materi.pack(side="right")

label_judul_huruf_materi = tk.Label(
    frame_materi, text='Isyarat huruf "A"',
    font=("Georgia", 26, "bold"), bg=BG_CREAM, fg=TEXT_DARK
)
label_judul_huruf_materi.pack(pady=(6, 4))

tk.Label(
    frame_materi, text="Perhatikan bentuk dan posisi tangan berikut.",
    font=("Arial", 11), bg=BG_CREAM, fg=TEXT_MUTED
).pack(pady=(0, 16))

card_foto_materi = tk.Frame(frame_materi, bg=SAND_BEIGE, padx=40, pady=25)
card_foto_materi.pack(pady=(0, 14))

label_gambar_materi = tk.Label(card_foto_materi, bg=SAND_BEIGE)
label_gambar_materi.pack()

card_hint_materi = tk.Frame(frame_materi, bg=CARD_WHITE, padx=20, pady=14, bd=1, relief="solid")
card_hint_materi.pack(pady=(0, 18))

label_nomor_hint = tk.Label(card_hint_materi, text="1", font=("Arial", 10, "bold"), bg=SAGE_GREEN, fg=TEXT_DARK, width=3)
label_nomor_hint.pack(side="left", padx=(0, 12))

label_teks_hint_materi = tk.Label(
    card_hint_materi, text="Kepalkan tangan, ibu jari berada di sisi telunjuk.",
    font=("Arial", 11), bg=CARD_WHITE, fg=TEXT_DARK, wraplength=460, justify="left"
)
label_teks_hint_materi.pack(side="left")

nav_materi = tk.Frame(frame_materi, bg=BG_CREAM)
nav_materi.pack()

btn_materi_prev = ctk.CTkButton(
    nav_materi, text="←  Sebelumnya", command=materi_sebelumnya,
    font=("Arial", 12, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
    text_color=TEXT_DARK, bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=160, height=42, corner_radius=21
)
btn_materi_prev.pack(side="left", padx=8)

btn_materi_next = ctk.CTkButton(
    nav_materi, text="Berikutnya  →", command=materi_berikutnya,
    font=("Arial", 12, "bold"), fg_color=GREEN_DARK, hover_color=GREEN_HOVER,
    text_color=CARD_WHITE, bg_color=BG_CREAM, width=180, height=42, corner_radius=21
)
btn_materi_next.pack(side="left", padx=8)


# HALAMAN 6: LAYAR SOAL LATIHAN & CHALLENGE
main_container = tk.Frame(root, bg=BG_CREAM, padx=45, pady=18)

top_kuis = tk.Frame(main_container, bg=BG_CREAM)
top_kuis.pack(fill="x", pady=(0, 8))

ctk.CTkButton(
    top_kuis, text="←  Kembali", command=lambda: tampilkan_halaman(frame_pilih_mode),
    font=("Arial", 11, "bold"), fg_color=CARD_WHITE, hover_color="#EFECE4",
    text_color=TEXT_DARK, bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    width=110, height=34, corner_radius=17
).pack(side="left")

progress_kuis = ctk.CTkProgressBar(top_kuis, width=380, height=8, progress_color=ACCENT_ORANGE, fg_color=BORDER_SOFT)
progress_kuis.pack(side="left", expand=True, padx=16)
progress_kuis.set(0.1)

label_progress_kuis = tk.Label(top_kuis, text="1/10  |  Skor: 0", font=("Arial", 10, "bold"), bg=BG_CREAM, fg=TEXT_MUTED)
label_progress_kuis.pack(side="right")

label_badge_kuis = tk.Label(
    main_container, text="✦ LATIHAN SIBI", font=("Arial", 9, "bold"),
    bg=CARD_WHITE, fg=TEXT_MUTED, padx=12, pady=4
)
label_badge_kuis.pack(pady=(2, 4))

label_judul_tanya = tk.Label(
    main_container, text="Isyarat apakah ini?",
    font=("Georgia", 22, "bold"), bg=BG_CREAM, fg=TEXT_DARK
)
label_judul_tanya.pack()

label_sub_tanya = tk.Label(
    main_container, text="Pilih jawaban yang paling tepat.",
    font=("Arial", 10), bg=BG_CREAM, fg=TEXT_MUTED
)
label_sub_tanya.pack(pady=(2, 4))

label_timer = tk.Label(
    main_container, text="⏳ 8 detik tersisa",
    font=("Arial", 11, "bold"), bg="#FFF3E0", fg=ACCENT_ORANGE, padx=14, pady=4
)

card_soal_gambar = tk.Frame(main_container, bg=SAGE_GREEN, padx=35, pady=18)
card_soal_gambar.pack(pady=(8, 12))

label_gambar = tk.Label(card_soal_gambar, bg=SAGE_GREEN)
label_gambar.pack()

frame_tombol = tk.Frame(main_container, bg=BG_CREAM)
frame_tombol.pack(pady=6)

tombol_pilihan = []
for i in range(4):
    btn = ctk.CTkButton(
        frame_tombol, text="", font=("Arial", 13, "bold"),
        width=260, height=48,
        fg_color=CARD_WHITE,
        hover_color="#EFECE4",
        text_color=TEXT_DARK,
        bg_color=BG_CREAM,
        border_width=1,
        border_color=BORDER_SOFT,
        corner_radius=12,
        anchor="w"
    )
    baris = i // 2
    kolom = i % 2
    btn.grid(row=baris, column=kolom, padx=10, pady=6)
    tombol_pilihan.append(btn)

label_feedback = tk.Label(
    main_container, text="",
    font=("Arial", 11, "bold"), bg=BG_CREAM, padx=16, pady=6
)
label_feedback.pack(pady=(4, 8))

# Baris Tombol Kontrol Kuis (Pause, Skip, Petunjuk, Restart)
frame_bawah = ctk.CTkFrame(main_container, fg_color=BG_CREAM)
frame_bawah.pack(pady=(4, 0))

btn_pause = ctk.CTkButton(
    frame_bawah, text="⏸  Pause", command=buka_popup_pause,
    fg_color=CARD_WHITE, hover_color="#EFECE4", text_color=TEXT_DARK,
    bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    font=("Arial", 11, "bold"), width=115, height=36, corner_radius=18
)
btn_pause.pack(side="left", padx=6)

btn_skip = ctk.CTkButton(
    frame_bawah, text="⏭  Skip", command=skip_soal,
    fg_color=CARD_WHITE, hover_color="#EFECE4", text_color=TEXT_DARK,
    bg_color=BG_CREAM, border_width=1, border_color=BORDER_SOFT,
    font=("Arial", 11, "bold"), width=110, height=36, corner_radius=18
)
btn_skip.pack(side="left", padx=6)

btn_petunjuk = ctk.CTkButton(
    frame_bawah, text="💡  Petunjuk", command=tampilkan_petunjuk,
    fg_color=SAND_BEIGE, hover_color="#CFC1A3", text_color=TEXT_DARK,
    bg_color=BG_CREAM,
    font=("Arial", 11, "bold"), width=120, height=36, corner_radius=18
)
btn_petunjuk.pack(side="left", padx=6)

ctk.CTkButton(
    frame_bawah, text="🔄  Restart", command=mulai_game,
    fg_color=GREEN_DARK, hover_color=GREEN_HOVER, text_color=CARD_WHITE,
    bg_color=BG_CREAM,
    font=("Arial", 11, "bold"), width=120, height=36, corner_radius=18
).pack(side="left", padx=6)

root.mainloop()
