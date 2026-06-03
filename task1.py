from deep_translator import GoogleTranslator
import tkinter as tk

def translate_text():
    text = input_text.get("1.0", tk.END)

    translated = GoogleTranslator(
        source='auto',
        target='ta'
    ).translate(text)

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, translated)

root = tk.Tk()
root.title("Language Translator")

input_text = tk.Text(root, height=5, width=40)
input_text.pack()

translate_button = tk.Button(
    root,
    text="Translate",
    command=translate_text
)
translate_button.pack()

output_text = tk.Text(root, height=5, width=40)
output_text.pack()

root.mainloop()