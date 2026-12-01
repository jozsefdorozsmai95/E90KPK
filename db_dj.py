import os
import openpyxl


class ExcelDB_DJ:
    def __init__(self, filename="users.xlsx", sheet_name="Users"):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.excel_file = os.path.join(base_dir, filename)
        self.sheet_name = sheet_name
        self.headers = ["fullname", "email", "username", "password"]

    def init_excel_dj(self):
        if not os.path.exists(self.excel_file):
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = self.sheet_name
            ws.append(self.headers)
            wb.save(self.excel_file)
            wb.close()

    def check_connection_dj(self):
        try:
            self.init_excel_dj()
            wb = openpyxl.load_workbook(self.excel_file)
            if self.sheet_name not in wb.sheetnames:
                ws = wb.create_sheet(self.sheet_name)
                ws.append(self.headers)
                wb.save(self.excel_file)
            wb.close()
            return True
        except Exception:
            return False

    def register_user_dj(self, fullname, email, username, password):
        if not self.check_connection_dj():
            return False, "Nincs Excel adatbázis kapcsolat (zárd be a fájlt)!"

        try:
            wb = openpyxl.load_workbook(self.excel_file)
            ws = wb[self.sheet_name]

            for row in ws.iter_rows(min_row=2, values_only=True):
                if not row or row[0] is None:
                    continue
                existing_email = str(row[1]).strip().lower()
                existing_username = str(row[2]).strip().lower()
                if existing_email == email.strip().lower() or existing_username == username.strip().lower():
                    wb.close()
                    return False, "Ez az email vagy felhasználónév már létezik!"

            ws.append([fullname, email, username, password])
            wb.save(self.excel_file)
            wb.close()
            return True, "Sikeres regisztráció!"
        except Exception:
            return False, "Hiba történt a mentés során (ellenőrizd, nincs-e nyitva a users.xlsx)!"

    def validate_user_dj(self, username, password):
        if not self.check_connection_dj():
            return None

        try:
            wb = openpyxl.load_workbook(self.excel_file)
            ws = wb[self.sheet_name]

            for row in ws.iter_rows(min_row=2, values_only=True):
                if not row or row[0] is None:
                    continue
                row_username = str(row[2])
                row_password = str(row[3])
                if row_username == username and row_password == password:
                    wb.close()
                    return True
            wb.close()
            return False
        except Exception:
            return None

    def get_all_users_dj(self):
        if not self.check_connection_dj():
            return []

        try:
            wb = openpyxl.load_workbook(self.excel_file)
            ws = wb[self.sheet_name]
            users = []
            for row in ws.iter_rows(min_row=2, values_only=True):
                if not row or row[0] is None:
                    continue
                fullname = str(row[0])
                email = str(row[1])
                uname = str(row[2])
                users.append((fullname, email, uname))
            wb.close()
            return users
        except Exception:
            return []


db_manager_dj = ExcelDB_DJ()


def check_db_dj():
    return db_manager_dj.check_connection_dj()


def register_user_dj(fullname, email, username, password):
    return db_manager_dj.register_user_dj(fullname, email, username, password)


def validate_user_dj(username, password):
    return db_manager_dj.validate_user_dj(username, password)


def get_all_users_dj():
    return db_manager_dj.get_all_users_dj()
