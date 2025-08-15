import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from googletrans import Translator

# Initialize translator
translator = Translator()

def generate_flashcards():
    src_lang = src_lang_var.get().strip().lower()
    tgt_lang = tgt_lang_var.get().strip().lower()
    words = words_text.get("1.0", tk.END).strip().split("\n")

    if not src_lang or not tgt_lang or not words:
        messagebox.showerror("Error", "Please fill in all fields!")
        return

    flashcards = []
    try:
        for word in words:
            translation = translator.translate(word, src=src_lang, dest=tgt_lang)
            flashcards.append(f"{word}  →  {translation.text}")
    except Exception as e:
        messagebox.showerror("Translation Failed", f"Error: {str(e)}")
        return

    # Display flashcards
    flashcard_display.delete("1.0", tk.END)
    for card in flashcards:
        flashcard_display.insert(tk.END, card + "\n")

def save_flashcards():
    flashcards_text = flashcard_display.get("1.0", tk.END).strip()
    if not flashcards_text:
        messagebox.showerror("Error", "No flashcards to save!")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(flashcards_text)
        messagebox.showinfo("Saved", "Flashcards saved successfully!")

# ----------------- UI -----------------
root = tk.Tk()
root.title("Language Learning Flashcard Generator")
root.geometry("600x600")
root.configure(bg="#f0f0f0")

title_label = tk.Label(root, text=" Language Learning Flashcard Generator", 
                       font=("Helvetica", 16, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

# Source & Target Language
frame_lang = tk.Frame(root, bg="#f0f0f0")
frame_lang.pack(pady=5)

tk.Label(frame_lang, text="Source Language (e.g., en):", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5)
src_lang_var = tk.StringVar()
tk.Entry(frame_lang, textvariable=src_lang_var, width=10).grid(row=0, column=1, padx=5)

tk.Label(frame_lang, text="Target Language (e.g., es):", bg="#f0f0f0").grid(row=0, column=2, sticky="w", padx=5)
tgt_lang_var = tk.StringVar()
tk.Entry(frame_lang, textvariable=tgt_lang_var, width=10).grid(row=0, column=3, padx=5)

# Words/Phrases input
tk.Label(root, text="Enter words/phrases (one per line):", bg="#f0f0f0").pack()
words_text = tk.Text(root, height=8, width=50)
words_text.pack(pady=5)

# Buttons
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=5)

tk.Button(button_frame, text="Generate Flashcards", command=generate_flashcards, 
          bg="#4CAF50", fg="white", width=20).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="Save to File", command=save_flashcards, 
          bg="#2196F3", fg="white", width=20).grid(row=0, column=1, padx=5)

# Flashcard display
tk.Label(root, text="Generated Flashcards:", bg="#f0f0f0").pack()
flashcard_display = tk.Text(root, height=15, width=60, wrap="word")
flashcard_display.pack(pady=5)

root.mainloop()
