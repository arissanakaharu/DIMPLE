import flet as ft
import firebase_admin
from firebase_admin import credentials, auth

# ======================================================
# KONFIGURASI FIREBASE
# Ganti path di bawah ini sesuai lokasi file Service
# Account Key (.json) milikmu.
# ======================================================
SERVICE_ACCOUNT_PATH = "credentials.json"

if not firebase_admin._apps:
    cred = credentials.Certificate(SERVICE_ACCOUNT_PATH)
    firebase_admin.initialize_app(cred)


def main(page: ft.Page):
    page.title = "Sign Up"
    page.bgcolor = "#F2F6FC"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.padding = 24
    page.window_width = 420
    page.window_height = 820

    # ----- Title & subtitle -----
    title = ft.Text(
        "Ready to Save?",
        size=32,
        weight=ft.FontWeight.BOLD,
        color="#5B8DEF",
        text_align=ft.TextAlign.CENTER,
    )

    subtitle = ft.Text(
        "Think first. Spend later.",
        size=16,
        color="#9AA5B1",
        text_align=ft.TextAlign.CENTER,
    )

    # ----- Email field -----
    email_field = ft.TextField(
        label="Email address",
        prefix_icon=ft.Icons.EMAIL_OUTLINED,
        border_radius=14,
        border_color="#E0E6F5",
        focused_border_color="#5B8DEF",
        bgcolor="#FFFFFF",
        filled=True,
        width=320,
    )

    # ----- Password field -----
    password_field = ft.TextField(
        label="Password",
        prefix_icon=ft.Icons.LOCK_OUTLINE,
        password=True,
        can_reveal_password=True,
        border_radius=14,
        border_color="#E0E6F5",
        focused_border_color="#5B8DEF",
        bgcolor="#FFFFFF",
        filled=True,
        width=320,
    )

    # ----- Pesan error / status -----
    error_text = ft.Text(
        "",
        color="#E53935",
        size=13,
        text_align=ft.TextAlign.CENTER,
        visible=False,
        width=320,
    )

    def show_snackbar(message: str, success: bool = True):
        page.snack_bar = ft.SnackBar(
            content=ft.Text(message),
            bgcolor="#43A047" if success else "#E53935",
        )
        page.snack_bar.open = True
        page.update()

    # ----- Logic Sign Up (Firebase Admin SDK) -----
    def sign_up_clicked(e):
        email = (email_field.value or "").strip()
        password = password_field.value or ""

        # reset pesan error
        error_text.visible = False
        error_text.value = ""

        # validasi sederhana di sisi UI
        if not email or not password:
            error_text.value = "Email dan password tidak boleh kosong."
            error_text.visible = True
            page.update()
            return

        if len(password) < 6:
            error_text.value = "Password minimal 6 karakter."
            error_text.visible = True
            page.update()
            return

        # tampilkan loading state pada tombol
        sign_up_button.disabled = True
        sign_up_button.content.value = "Memproses..."
        page.update()

        try:
            user_record = auth.create_user(
                email=email,
                password=password,
            )
            show_snackbar(f"Akun berhasil dibuat untuk {user_record.email}!", success=True)
            email_field.value = ""
            password_field.value = ""

        except auth.EmailAlreadyExistsError:
            error_text.value = "Email sudah terdaftar. Silakan gunakan email lain atau login."
            error_text.visible = True

        except ValueError as ve:
            # contoh: format email tidak valid, password terlalu pendek, dll.
            error_text.value = f"Input tidak valid: {ve}"
            error_text.visible = True

        except Exception as ex:
            error_text.value = f"Terjadi kesalahan: {ex}"
            error_text.visible = True

        finally:
            sign_up_button.disabled = False
            sign_up_button.content.value = "Sign Up"
            page.update()

    sign_up_button = ft.ElevatedButton(
        content=ft.Text("Sign Up", size=18, weight=ft.FontWeight.BOLD),
        width=320,
        height=52,
        bgcolor="#5B8DEF",
        color="#FFFFFF",
        style=ft.ButtonStyle(
            shape=ft.RoundedRectangleBorder(radius=26),
        ),
        on_click=sign_up_clicked,
    )

    # ----- Divider "or continue with" -----
    divider_row = ft.Row(
        controls=[
            ft.Container(expand=True, height=1, bgcolor="#E0E6F0"),
            ft.Container(
                content=ft.Text("or continue with", color="#9AA5B1", size=12),
                padding=ft.Padding(left=10, top=0, right=10, bottom=0),
            ),
            ft.Container(expand=True, height=1, bgcolor="#E0E6F0"),
        ],
        width=320,
        alignment=ft.MainAxisAlignment.CENTER,
    )

    # ----- Tombol Google -----
    def google_signin_clicked(e):
        # CATATAN PENTING:
        # firebase-admin (Service Account Key) adalah SDK sisi-server dan
        # TIDAK BISA digunakan untuk login interaktif dengan Google (OAuth).
        # Admin SDK hanya bisa membuat/mengelola user, bukan memverifikasi
        # login pengguna.
        #
        # Untuk tombol "Sign in with Google" di aplikasi desktop Flet,
        # kamu perlu:
        #   1. Library OAuth desktop, mis. google-auth-oauthlib, untuk
        #      membuka browser dan mendapatkan ID token Google.
        #   2. Verifikasi ID token tersebut ke Firebase, atau pakai
        #      auth.verify_id_token() di sisi server.
        #
        # Beri tahu aku kalau kamu mau aku buatkan alur ini juga.
        show_snackbar(
            "Login Google butuh setup OAuth tambahan (lihat komentar di kode).",
            success=False,
        )

    google_button = ft.Container(
        content=ft.Text("G", size=24, weight=ft.FontWeight.BOLD, color="#EA4335"),
        width=56,
        height=56,
        border_radius=28,
        bgcolor="#FFFFFF",
        border=ft.Border.all(1, "#E0E6F0"),
        alignment=ft.Alignment.CENTER,
        on_click=google_signin_clicked,
        ink=True,
    )

    # ----- Card container -----
    card = ft.Container(
        content=ft.Column(
            controls=[
                title,
                ft.Container(height=6),
                subtitle,
                ft.Container(height=32),
                email_field,
                ft.Container(height=16),
                password_field,
                ft.Container(height=8),
                error_text,
                ft.Container(height=16),
                sign_up_button,
                ft.Container(height=20),
                divider_row,
                ft.Container(height=20),
                google_button,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            tight=True,
        ),
        bgcolor="#FFFFFF",
        border_radius=24,
        padding=36,
        width=380,
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=24,
            color="#1A1A1A1A",
            offset=ft.Offset(0, 8),
        ),
    )

    page.add(card)


ft.app(target=main)