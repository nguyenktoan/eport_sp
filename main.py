"""
main.py — Entry point với Splash Screen
Dùng 1 mainloop duy nhất: splash là CTkToplevel của app chính,
app chính withdraw() khi chưa ready, deiconify() sau khi load xong.
"""
import sys
import os
import threading

sys.path.insert(0, os.path.dirname(__file__))

import customtkinter as ctk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

C_BG     = "#0c0f18"
C_PANEL  = "#141825"
C_ACCENT = "#00d4aa"
C_TEXT   = "#e2e8f0"
C_MUTED  = "#4a5680"


def main():
    # ── App chính là root — ẩn đi trong lúc load ──────────────────────────
    root = ctk.CTk()
    root.withdraw()
    root.title("EDO Extractor Pro  ·  v5.0")
    
    # Căn giữa cửa sổ dựa trên kích thước màn hình
    sw = root.winfo_screenwidth()
    sh = root.winfo_screenheight()
    w = min(1280, sw - 100)
    h = min(760, sh - 80)
    x = max(0, (sw - w) // 2)
    y = max(0, (sh - h) // 2)
    
    root.geometry(f"{w}x{h}+{x}+{y}")
    root.minsize(960, 600)
    root.configure(fg_color=C_BG)
    root.resizable(True, True)

    # ── Splash là Toplevel của root — dùng chung 1 mainloop ───────────────
    splash = ctk.CTkToplevel(root)
    splash.overrideredirect(True)
    splash.configure(fg_color=C_BG)
    splash.resizable(False, False)
    splash.attributes("-topmost", True)

    W, H = 380, 220
    sw = splash.winfo_screenwidth()
    sh = splash.winfo_screenheight()
    splash.geometry(f"{W}x{H}+{(sw-W)//2}+{(sh-H)//2}")

    # ── Build splash UI ───────────────────────────────────────────────────
    ctk.CTkFrame(splash, fg_color=C_ACCENT, height=3, corner_radius=0
                 ).place(x=0, y=0, relwidth=1)

    ctk.CTkLabel(
        splash, text="⬡",
        font=ctk.CTkFont(family="Segoe UI", size=56, weight="bold"),
        text_color=C_ACCENT,
    ).place(relx=0.5, y=42, anchor="n")

    ctk.CTkLabel(
        splash, text="EDO EXTRACTOR PRO",
        font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
        text_color=C_TEXT,
    ).place(relx=0.5, y=114, anchor="n")

    ctk.CTkLabel(
        splash, text="CMA CGM  ·  COSCO  ·  Maersk",
        font=ctk.CTkFont(family="Segoe UI", size=12),
        text_color=C_MUTED,
    ).place(relx=0.5, y=138, anchor="n")

    pbar = ctk.CTkProgressBar(
        splash, width=300, height=4,
        progress_color=C_ACCENT, fg_color="#1a2035", corner_radius=2,
    )
    pbar.set(0)
    pbar.place(relx=0.5, y=166, anchor="n")

    status_var = ctk.StringVar(value="Đang khởi động...")
    ctk.CTkLabel(
        splash, textvariable=status_var,
        font=ctk.CTkFont(family="Segoe UI", size=11),
        text_color=C_MUTED,
    ).place(relx=0.5, y=182, anchor="n")

    def set_status(text, progress):
        """Thread-safe: dùng root.after thay vì gọi trực tiếp."""
        root.after(0, lambda: (
            status_var.set(text),
            pbar.set(progress),
        ))

    # ── Background thread: load nặng ──────────────────────────────────────
    _result = {}   # dùng dict để truyền kết quả ra ngoài thread

    def load_heavy():
        set_status("Đang tải thư viện...", 0.1)
        import pdfplumber                       # noqa: F401
        set_status("Đang tải thư viện...", 0.3)
        import pandas                           # noqa: F401
        set_status("Đang tải thư viện...", 0.55)
        import openpyxl                         # noqa: F401
        set_status("Đang tải thư viện...", 0.7)

        set_status("Khởi tạo cơ sở dữ liệu...", 0.82)
        from db.history_store import get_store
        store = get_store()

        set_status("Chuẩn bị giao diện...", 0.93)
        from gui.app_window import EDOExtractorApp

        set_status("Sẵn sàng!", 1.0)
        _result["store"] = store
        _result["App"]   = EDOExtractorApp
        _result["done"]  = True

    t = threading.Thread(target=load_heavy, daemon=True)
    t.start()

    # ── Poll: khi load xong → build app vào root → hiện root ──────────────
    def check_ready():
        if not _result.get("done"):
            root.after(50, check_ready)   # thử lại sau 50ms
            return

        # Load xong — build nội dung vào root
        EDOExtractorApp = _result["App"]
        store           = _result["store"]
        EDOExtractorApp._setup(root, store)   # inject vào root thay vì tạo CTk mới

        # Ẩn splash, hiện root
        root.after(80, splash.destroy)
        root.after(100, root.deiconify)

    root.after(50, check_ready)
    root.mainloop()


if __name__ == "__main__":
    main()
