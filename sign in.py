import flet as ft

def main(page: ft.Page):
    page.title = "Ready to Save?"
    page.alignment = "center"
    page.horizontal_alignment = "center"
    page.bgcolor = "#F5F7FA" 

    # ==========================================
    # 1. BAGIAN "MODEL" (Logika & Pengontrol Form)
    # ==========================================
    email_input = ft.TextField(
        label="Email address",
        prefix_icon="email", 
        border_radius=10,
        bgcolor="white",
    )
    
    password_input = ft.TextField(
        label="Password",
        prefix_icon="lock", 
        password=True,
        can_reveal_password=True, 
        border_radius=10,
        bgcolor="white",
    )

    def tombol_signin_diklik(e):
        print(f"Mencoba Login dengan Email: {email_input.value}")

    # ==========================================
    # 2. BAGIAN "WIDGET" (Struktur Tampilan / UI)
    # ==========================================
    kartu_login = ft.Container(
        content=ft.Column(
            controls=[
                # Judul Utama & Subtitle
                ft.Text("Ready to Save?", size=28, weight=ft.FontWeight.BOLD, color="#4A80B4", text_align="center"),
                ft.Text("Think first. Spend later.", size=14, color="grey"),
                ft.Container(height=10), 

                # Input Form (Email & Password)
                email_input,
                password_input,

                # Tombol Forgot Password
                ft.Row(
                    controls=[ft.Text("Forgot Password?", color="#4A80B4", size=12)],
                    alignment="end",
                ),
                ft.Container(height=10),

                # Tombol Sign In
                ft.ElevatedButton(
                    content=ft.Text("Sign In", color="white", weight=ft.FontWeight.BOLD),
                    width=350,
                    height=50,
                    style=ft.ButtonStyle(
                        bgcolor="#4A80B4",
                        shape=ft.RoundedRectangleBorder(radius=10),
                    ),
                    on_click=tombol_signin_diklik,
                ),
                ft.Container(height=10),

                # Pembatas "or continue with"
                ft.Row(
                    controls=[
                        ft.Container(expand=True, height=1, bgcolor="grey"),
                        ft.Text(" or continue with ", size=12, color="grey"),
                        ft.Container(expand=True, height=1, bgcolor="grey"),
                    ],
                    alignment="center",
                ),
                ft.Container(height=10),

                # Tombol Google Log In (Sudah DIKONDISIKAN AMAN dari error ft.border)
                ft.Container(
                    content=ft.Image(
                        src="https://upload.wikimedia.org/wikipedia/commons/5/53/Google_%22G%22_Logo.svg", 
                        width=24, 
                        height=24
                    ),
                    alignment=ft.alignment.Alignment(0, 0),
                    border_radius=10,
                    width=60,
                    height=50,
                    bgcolor="#F0F2F5", # Menggunakan abu-abu lembut agar tetap manis tanpa garis pembatas
                )
            ],
            horizontal_alignment="center",
            spacing=15,
        ),
        bgcolor="white",
        padding=40,
        border_radius=20,
        width=380,
    )

    page.add(kartu_login)

ft.app(target=main)