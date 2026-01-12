import customtkinter as ctk
import pyjokes
import winsound
from tkinter import filedialog

# -------------------- App Class --------------------

class ModernJokeGenerator(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Window
        self.title("😂 Modern Joke Generator")
        self.geometry("900x500")

        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("blue")

        self.joke_history = []

        self.create_ui()

    # -------------------- UI --------------------

    def create_ui(self):

        # Sidebar
        sidebar = ctk.CTkFrame(self, width=220)
        sidebar.pack(side="left", fill="y", padx=10, pady=10)

        ctk.CTkLabel(sidebar, text="🎭 Settings", font=("Arial", 18, "bold")).pack(pady=10)

        # Category
        self.category = ctk.StringVar(value="neutral")
        ctk.CTkLabel(sidebar, text="Category").pack(pady=(10, 0))
        ctk.CTkOptionMenu(
            sidebar,
            variable=self.category,
            values=["neutral", "chuck", "all"]
        ).pack(pady=5)

        # Language
        self.language = ctk.StringVar(value="en")
        ctk.CTkLabel(sidebar, text="Language").pack(pady=(10, 0))
        ctk.CTkOptionMenu(
            sidebar,
            variable=self.language,
            values=["en", "de", "es", "it", "eu", "gl"]
        ).pack(pady=5)

        # Theme
        ctk.CTkButton(
            sidebar,
            text="Toggle Theme",
            command=self.toggle_theme
        ).pack(pady=20)

        # Main Area
        main = ctk.CTkFrame(self)
        main.pack(side="left", fill="both", expand=True, padx=10, pady=10)

        ctk.CTkLabel(main, text="😂 Joke Generator", font=("Arial", 22, "bold")).pack(pady=10)

        # Text Box
        self.textbox = ctk.CTkTextbox(main, height=150)
        self.textbox.pack(fill="x", padx=10, pady=10)
        self.textbox.insert("0.0", "Click Generate to get a joke 😂")

        # Buttons
        btn_frame = ctk.CTkFrame(main)
        btn_frame.pack(pady=10)

        ctk.CTkButton(btn_frame, text="Generate", command=self.generate_joke).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Copy", command=self.copy_joke).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Save", command=self.save_joke).pack(side="left", padx=5)

        # History
        ctk.CTkLabel(main, text="📜 Joke History").pack(pady=(15, 5))
        self.history_box = ctk.CTkTextbox(main, height=150)
        self.history_box.pack(fill="both", padx=10, pady=5)

    # -------------------- Logic --------------------

    def generate_joke(self):
        category = self.category.get()
        language = self.language.get()

        if category == "all":
            joke = pyjokes.get_joke(language=language)
        else:
            joke = pyjokes.get_joke(category=category, language=language)

        self.textbox.delete("0.0", "end")
        self.textbox.insert("0.0", joke)

        self.joke_history.append(joke)
        self.update_history()

        self.play_sound()

    def update_history(self):
        self.history_box.delete("0.0", "end")
        for i, joke in enumerate(self.joke_history, 1):
            self.history_box.insert("end", f"{i}. {joke}\n\n")

    def copy_joke(self):
        self.clipboard_clear()
        self.clipboard_append(self.textbox.get("0.0", "end").strip())

    def save_joke(self):
        joke = self.textbox.get("0.0", "end").strip()
        if not joke:
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(joke)

    def toggle_theme(self):
        current = ctk.get_appearance_mode()
        ctk.set_appearance_mode("Light" if current == "Dark" else "Dark")

    def play_sound(self):
        winsound.MessageBeep(winsound.MB_ICONASTERISK)


# -------------------- Run App --------------------

if __name__ == "__main__":
    app = ModernJokeGenerator()
    app.mainloop()