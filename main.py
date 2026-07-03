import customtkinter as ctk
from register import open_register
from login import open_login

# ---------------- Theme ---------------- #
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# ---------------- Main Window ---------------- #
app = ctk.CTk()
app.title("Purple Bank Management System")
app.geometry("800x550")
app.resizable(False, False)

# Background Color
app.configure(fg_color="#F3E8FF")

# ---------------- Title ---------------- #

title = ctk.CTkLabel(
    app,
    text="🏦 Purple Bank",
    font=("Arial", 32, "bold"),
    text_color="#6B21A8"
)
title.pack(pady=30)

subtitle = ctk.CTkLabel(
    app,
    text="Modern Bank Management System",
    font=("Arial",18),
    text_color="#444444"
)
subtitle.pack()

# ---------------- Buttons ---------------- #

login_btn = ctk.CTkButton(
    app,
    text="Login",
    width=250,
    height=45,
    corner_radius=15,
    fg_color="#7E22CE",
    hover_color="#6B21A8",
    command=lambda: open_login(app)
)

login_btn.pack(pady=20)

register_btn = ctk.CTkButton(
    app,
    text="Create Account",
    width=250,
    height=45,
    corner_radius=15,
    fg_color="#9333EA",
    hover_color="#7E22CE",
    command=lambda: open_register(app)
)

register_btn.pack(pady=10)

exit_btn = ctk.CTkButton(
    app,
    text="Exit",
    width=250,
    height=45,
    corner_radius=15,
    fg_color="#DC2626",
    hover_color="#B91C1C",
    command=app.destroy
)

exit_btn.pack(pady=30)

app.mainloop()