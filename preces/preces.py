import json
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import csv 

JSON_FILE = "preces.json"

# Ieladē datus no JSON
try:
    with open(JSON_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
except FileNotFoundError:
    data = []

# Saglabā datus JSON failā
def save_data():
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# Kārto datus pēc Tips alfabētiski vai dilstoši
def sort_items():
    order = simpledialog.askstring("Kārtošana", "Ievadi 'a' alfabētiskai vai 'd' dilstošai kārtībai:")
    if order not in ("a", "d"):
        messagebox.showwarning("Kļūda", "Nepareiza opcija!")
        return
    reverse = True if order == "d" else False
    data.sort(key=lambda x: x["Tips"], reverse=reverse)
    refresh_table()

# Eksportē datus uz CSV
def export_to_csv():
    filename = simpledialog.askstring("Eksports", "Ievadi CSV faila nosaukumu (bez .csv):")
    if not filename:
        return
    try:
        with open(f"{filename}.csv", "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["Tips", "Razotajs", "Cena(EUR)"])
            writer.writeheader()
            writer.writerows(data)
        messagebox.showinfo("Eksports", f"Dati veiksmīgi eksportēti uz {filename}.csv")
    except Exception as e:
        messagebox.showerror("Kļūda", f"Neizdevās eksportēt CSV:\n{e}")

# Pārlādē tabulu
def refresh_table():
    for row in table.get_children():
        table.delete(row)
    for item in data:
        table.insert("", "end", values=(item["Tips"], item["Razotajs"], item["Cena(EUR)"]))

# Pievieno jaunu produktu
def add_item():
    tips = simpledialog.askstring("Jauns Produkts", "Tips:")
    raz = simpledialog.askstring("Jauns Produkts", "Ražotājs:")
    cena = simpledialog.askfloat("Jauns Produkts", "Cena (EUR):")
    
    # So kodu atkārto gandrīz katrā komandā, lai pārbaudītu, ka ir ievadīti dati
    if tips and raz and cena is not None:
        data.append({"Tips": tips, "Razotajs": raz, "Cena(EUR)": cena})
        save_data()
        refresh_table()

# Maini izvēlēto produktu
def edit_item():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Kļūda", "Nav izvēlēta neviena prece.")
        return
    index = table.index(selected[0])
    item = data[index]
    
    # 3 logi, kur vajadzīgs ievietot prasīto informāciju 

    new_tips = simpledialog.askstring("Rediģēt", "Tips:", initialvalue=item["Tips"])
    new_raz = simpledialog.askstring("Rediģēt", "Ražotājs:", initialvalue=item["Razotajs"])
    new_cena = simpledialog.askfloat("Rediģēt", "Cena (EUR):", initialvalue=item["Cena(EUR)"])

    if new_tips and new_raz and new_cena is not None:
        data[index] = {"Tips": new_tips, "Razotajs": new_raz, "Cena(EUR)": new_cena}
        save_data()
        refresh_table()

# Dzēs produktu
def delete_item():
    selected = table.selection()
    if not selected:
        messagebox.showwarning("Kļūda", "Nav izvēlēta neviena prece.")
        return
    index = table.index(selected[0])
    del data[index]
    save_data()
    refresh_table()

# Grafiskā lietotāja interface setups
root = tk.Tk()
root.title("Cenu Katalogs")

columns = ("Tips", "Razotajs", "Cena(EUR)")
table = ttk.Treeview(root, columns=columns, show="headings", height=10)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=150)

table.pack(padx=10, pady=10)

# pievieno pogu logus un funkcionalitāti

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="Pievienot", command=add_item).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Rediģēt", command=edit_item).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Dzēst", command=delete_item).grid(row=0, column=2, padx=5)
tk.Button(btn_frame, text="Kārtot", command=sort_items).grid(row=0, column=3, padx=5)
tk.Button(btn_frame, text="Eksportēt CSV", command=export_to_csv).grid(row=0, column=4, padx=5)

# Pārlāde tabulu, palaid kodu, līdz lietotājs iziet no programmas.
refresh_table()
root.mainloop()

