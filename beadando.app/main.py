import tkinter as tk
from hn_module import hn_sajat_fuggveny, HNOSZTALY, hn_fajl_mentes, hn_fajl_beolvas, math_peldak

def app():
    root = tk.Tk()
    root.title("Beadando App")

    label = tk.Label(root, text="Írj be valamit:")
    label.pack()

    entry = tk.Entry(root)
    entry.pack()

    output = tk.Label(root, text="")
    output.pack()

    def on_click():
        szoveg = entry.get()
        sajat = hn_sajat_fuggveny(szoveg)
        obj = HNOSZTALY("Hallgató")
        eredmeny = math_peldak()
        hn_fajl_mentes(szoveg)
        output.config(text=f"{sajat} | {obj.hn_kiir()} | {eredmeny}")

    def on_read():
        tartalom = hn_fajl_beolvas()
        output.config(text=f"Fájl tartalma: {tartalom}")

    button = tk.Button(root, text="Futtatás", command=on_click)
    button.pack()

    read_button = tk.Button(root, text="Fájl beolvasása", command=on_read)
    read_button.pack()

    root.mainloop()

if __name__ == "__main__":
    app()
