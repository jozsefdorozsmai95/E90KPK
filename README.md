# Felhasználói regisztrációs és bejelentkező alkalmazás

## Hallgató
Dorozsmai József (DJ)

## Feladat leírása
Ez a Python alkalmazás felhasználói regisztrációt és bejelentkezést valósít meg a Python beépített `tkinter` grafikus felületével. A program a felhasználói adatokat helyi Excel fájlban (`users.xlsx`) tárolja és kezeli az `openpyxl` külső modul segítségével. Regisztrációkor ellenőrzi a mezők kitöltöttségét, a jelszó hosszát és egyezését, az e-mail cím formátumát, valamint a felhasználónév és e-mail egyediségét. Sikeres bejelentkezés után új ablakban listázza a regisztrált felhasználókat.

### Indításhoz szükséges modulok telepítése
A `tkinter` és az `os` a Python beépített standard moduljai, így külön csak az `openpyxl` modult kell telepíteni:
```bash
pip install -r requirements.txt
```
Fő indítófájl: `main.py`

## Modulok és a modulokban használt függvények

### 1. Tanult modulok (beépített)
- **`tkinter`** (grafikus felület és eseménykezelés) és **`tkinter.messagebox`**:
  - `tk.Tk()` – alapablak (`root`) létrehozása
  - `tk.Toplevel()` – alablakok megnyitása a regisztrációhoz és a felhasználói listához
  - `tk.Frame()` – elrendezési keretek létrehozása
  - `tk.Label()` – szöveges címkék és státuszüzenet megjelenítése
  - `tk.Entry()` – szövegbeviteli mezők létrehozása
  - `tk.Button()` – eseménykezelővel (`command=...`) ellátott gombok létrehozása
  - `tk.Text()` – többsoros szövegdoboz létrehozása a felhasználók listázásához
  - `messagebox.showinfo()` – információs felugró ablak megjelenítése
  - `messagebox.showwarning()` – figyelmeztető üzenet megjelenítése hibás adatbevitelkor
  - `messagebox.showerror()` – hibaüzenet megjelenítése
- **`os`** (fájl- és útvonalkezelés):
  - `os.path.abspath()` – az aktuális fájl abszolút elérési útjának lekérdezése
  - `os.path.dirname()` – a könyvtár elérési útjának meghatározása
  - `os.path.join()` – fájlelérési út összefűzése (`users.xlsx`)
  - `os.path.exists()` – a `users.xlsx` fájl létezésének ellenőrzése

### 2. Bemutatandó külső modul (legalább 3 függvénnyel / metódussal)
- **`openpyxl`** (Excel fájlkezelés):
  - `openpyxl.Workbook()` – új Excel munkafüzet létrehozása, ha a `users.xlsx` még nem létezik
  - `openpyxl.load_workbook()` – meglévő Excel munkafüzet megnyitása olvasásra és írásra
  - `wb.create_sheet()` – új munkalap (`Users`) létrehozása, ha hiányzik
  - `ws.append()` – fejléc vagy új felhasználói sor hozzáfűzése
  - `ws.iter_rows()` – munkalap sorainak bejárása felhasználó-kereséshez és listázáshoz
  - `wb.save()` – módosítások mentése az Excel fájlba
  - `wb.close()` – munkafüzet lezárása

### 3. Saját modulok (monogrammal)
- **`db_dj.py`** (Excel adatbázis-kezelő modul):
  - `check_db_dj()` – ellenőrzi az Excel fájl elérhetőségét és írási/olvasási kapcsolatát
  - `register_user_dj()` – új felhasználó regisztrálása egyediség-ellenőrzéssel
  - `validate_user_dj()` – bejelentkezési adatok (felhasználónév és jelszó) ellenőrzése
  - `get_all_users_dj()` – az összes regisztrált felhasználó lekérdezése
- **`register_window_dj.py`** (regisztrációs ablak modul):
  - `check_email_dj()` – ellenőrzi az e-mail cím formátumát karakter- és szövegműveletekkel (`in`, `split`, `len`)
  - `open_register_window_dj()` – megnyitja a regisztrációs ablakot
  - `do_register_dj()` – ellenőrzi a mezőket és elindítja a regisztrációt
- **`user_window_dj.py`** (felhasználói lista ablak modul):
  - `open_user_window_dj()` – megjeleníti a bejelentkezett felhasználót és a regisztráltak listáját
- **`main.py`** (főprogram):
  - `open_register_dj()` – a regisztrációs ablak megnyitását kezelő metódus
  - `login_user_dj()` – a bejelentkezés gomb eseménykezelő metódusa

## Osztályok

- **`ExcelDB_DJ`** (`db_dj.py` modulban):
  - `__init__()` – beállítja az Excel fájl elérési útját, a munkalap nevét és az oszlopfejléceket
  - `init_excel_dj()` – létrehozza a `users.xlsx` fájlt a fejlécekkel, ha még nem létezik
  - `check_connection_dj()` – ellenőrzi, hogy a munkafüzet megnyitható és szerkeszthető-e
  - `register_user_dj()` – ellenőrzi az e-mail és felhasználónév egyediségét, majd menti az új felhasználót
  - `validate_user_dj()` – megkeresi a felhasználót és ellenőrzi a jelszavát
  - `get_all_users_dj()` – visszaadja az összes mentett felhasználót listában
- **`LoginApp_DJ`** (`main.py` modulban, `app` példánynévvel):
  - `__init__()` – felépíti a főablak (`root`) grafikus elemeit és ellenőrzi az Excel fájl állapotát
  - `open_register_dj()` – megnyitja a regisztrációs ablakot
  - `login_user_dj()` – kezeli a bejelentkezési eseményt
