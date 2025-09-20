import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os


FILENAME = "student_1.csv"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  
FILENAME = os.path.join(BASE_DIR, "students_1.csv")

# ------------------ توابع کمکی ------------------
def is_number(value):
    return value.isdigit()
#برای شماره دانشجویی

def is_text(value):
     # نام و نام خانوادگی می‌تواند شامل حروف و فاصله باشد
    return all(ch.isalpha() or ch.isspace() for ch in value)


def is_field(value):
    # رشته می‌تواند شامل حروف و فاصله باشد
    return all(ch.isalpha() or ch.isspace() for ch in value)


def load_students():
    students = []
    if os.path.exists(FILENAME):
        with open(FILENAME, newline='', encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            students = list(reader)
    return students


def save_students(students):
    with open(FILENAME, "w", newline='', encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerows(students)


# ------------------ کلاس برنامه ------------------
class StudentManager:
    def __init__(self, root):
        self.root = root
        self.root.title("مدیریت دانشجو")

        # فرم ورود اطلاعات
        frame_form = tk.LabelFrame(root, text="اطلاعات دانشجو")
        frame_form.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_form, text="نام:").grid(row=0, column=0, padx=5, pady=5)
        self.entry_name = tk.Entry(frame_form)
        self.entry_name.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="نام خانوادگی:").grid(row=0, column=2, padx=5, pady=5)
        self.entry_family = tk.Entry(frame_form)
        self.entry_family.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(frame_form, text="رشته:").grid(row=1, column=0, padx=5, pady=5)
        self.entry_field = tk.Entry(frame_form)
        self.entry_field.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_form, text="شماره دانشجویی:").grid(row=1, column=2, padx=5, pady=5)
        self.entry_id = tk.Entry(frame_form)
        self.entry_id.grid(row=1, column=3, padx=5, pady=5)

        self.btn_save = tk.Button(frame_form, text="ذخیره", command=self.add_student)
        self.btn_save.grid(row=2, column=0, columnspan=4, pady=5)

        # بخش سرچ
        frame_search = tk.LabelFrame(root, text="جستجو")
        frame_search.pack(fill="x", padx=10, pady=5)

        self.search_by = ttk.Combobox(frame_search, values=["نام", "نام خانوادگی", "رشته", "شماره دانشجویی"])
        self.search_by.set("نام")
        self.search_by.grid(row=0, column=0, padx=5, pady=5)

        self.entry_search = tk.Entry(frame_search)
        self.entry_search.grid(row=0, column=1, padx=5, pady=5)

        self.btn_search = tk.Button(frame_search, text="جستجو", command=self.search_student)
        self.btn_search.grid(row=0, column=2, padx=5, pady=5)

        self.btn_show_all = tk.Button(frame_search, text="نمایش همه", command=self.load_all)
        self.btn_show_all.grid(row=0, column=3, padx=5, pady=5)

        # جدول نمایش
        self.tree = ttk.Treeview(root, columns=("name", "family", "field", "id"), show="headings")
        self.tree.heading("name", text="نام")
        self.tree.heading("family", text="نام خانوادگی")
        self.tree.heading("field", text="رشته")
        self.tree.heading("id", text="شماره دانشجویی")
        self.tree.pack(fill="both", expand=True, padx=10, pady=5)

        # دکمه ویرایش و حذف
        frame_actions = tk.Frame(root)
        frame_actions.pack(fill="x", padx=10, pady=5)

        self.btn_edit = tk.Button(frame_actions, text="ویرایش", command=self.edit_student)
        self.btn_edit.pack(side="left", padx=5)

        self.btn_delete = tk.Button(frame_actions, text="حذف", command=self.delete_student)
        self.btn_delete.pack(side="left", padx=5)

        self.btn_delete_all = tk.Button(frame_actions, text="حذف همه", command=self.delete_all_students)
        self.btn_delete_all.pack(side="left", padx=5)

        self.load_all()

    # ------------------ توابع CRUD ------------------
    def add_student(self):
        name = self.entry_name.get().strip()
        family = self.entry_family.get().strip()
        field = self.entry_field.get().strip()
        sid = self.entry_id.get().strip()

        # اعتبارسنجی
        if not name or not family or not field or not sid:
            messagebox.showerror("خطا", "لطفا همه فیلدها را پر کنید.")
            return
        if not is_text(name):
            messagebox.showerror("خطا", "لطفا برای نام فقط کاراکتر وارد کنید.")
            return
        if not is_text(family):
            messagebox.showerror("خطا", "لطفا برای نام خانوادگی فقط کاراکتر وارد کنید.")
            return
        if not is_field(field):
            messagebox.showerror("خطا", "رشته فقط می‌تواند شامل حروف و فاصله باشد.")
            return
        if not (is_number(sid) and len(sid) == 14):
            messagebox.showerror("خطا", "شماره دانشجویی باید فقط عدد و دقیقا 14 رقم باشد.")
            return

        students = load_students()
        for s in students:
            if s[3].lstrip("'") == sid:  # چک تکراری بودن
                messagebox.showerror("خطا", "این شماره دانشجویی قبلا ثبت شده است.")
                return

        # ذخیره شماره دانشجویی به صورت متن
        students.append([name, family, field, "'" + sid])
        save_students(students)
        self.load_all()

        self.entry_name.delete(0, tk.END)
        self.entry_family.delete(0, tk.END)
        self.entry_field.delete(0, tk.END)
        self.entry_id.delete(0, tk.END)

    def load_all(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        students = load_students()
        for s in students:
            self.tree.insert("", tk.END, values=s)

    def search_student(self):
        key = self.entry_search.get().strip()
        field = self.search_by.get()

        students = load_students()
        results = []
        for s in students:
            if field == "نام" and key in s[0]:
                results.append(s)
            elif field == "نام خانوادگی" and key in s[1]:
                results.append(s)
            elif field == "رشته" and key in s[2]:
                results.append(s)
            elif field == "شماره دانشجویی" and key in s[3]:
                results.append(s)

        for i in self.tree.get_children():
            self.tree.delete(i)
        for s in results:
            self.tree.insert("", tk.END, values=s)

    def edit_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("هشدار", "لطفا یک رکورد انتخاب کنید.")
            return
        values = self.tree.item(selected[0], "values")

        # باز کردن پنجره ویرایش
        edit_win = tk.Toplevel(self.root)
        edit_win.title("ویرایش")

        tk.Label(edit_win, text="نام:").grid(row=0, column=0)
        e_name = tk.Entry(edit_win)
        e_name.grid(row=0, column=1)
        e_name.insert(0, values[0])

        tk.Label(edit_win, text="نام خانوادگی:").grid(row=1, column=0)
        e_family = tk.Entry(edit_win)
        e_family.grid(row=1, column=1)
        e_family.insert(0, values[1])

        tk.Label(edit_win, text="رشته:").grid(row=2, column=0)
        e_field = tk.Entry(edit_win)
        e_field.grid(row=2, column=1)
        e_field.insert(0, values[2])

        tk.Label(edit_win, text="شماره دانشجویی:").grid(row=3, column=0)
        e_id = tk.Entry(edit_win)
        e_id.grid(row=3, column=1)
        e_id.insert(0, values[3].lstrip("'"))

        def save_edit():
            new_name = e_name.get().strip()
            new_family = e_family.get().strip()
            new_field = e_field.get().strip()
            new_id = e_id.get().strip()

            if not new_name or not new_family or not new_field or not new_id:
                messagebox.showerror("خطا", "همه فیلدها الزامی است.")
                return
            if not is_text(new_name) or not is_text(new_family):
                messagebox.showerror("خطا", "نام و نام خانوادگی باید فقط شامل حروف باشند.")
                return
            if not is_field(new_field):
                messagebox.showerror("خطا", "رشته فقط می‌تواند شامل حروف و فاصله باشد.")
                return
            if not (is_number(new_id) and len(new_id) == 14):
                messagebox.showerror("خطا", "شماره دانشجویی باید فقط عدد و دقیقا 14 رقم باشد.")
                return

            students = load_students()
            # بررسی تکراری بودن شماره دانشجویی (به جز رکورد فعلی)
            for s in students:
                if s != list(values) and s[3].lstrip("'") == new_id:
                    messagebox.showerror("خطا", "این شماره دانشجویی قبلا وجود دارد.")
                    return

            # بروزرسانی رکورد
            for i, s in enumerate(students):
                if s == list(values):
                    students[i] = [new_name, new_family, new_field, "'" + new_id]
                    break
            save_students(students)
            self.load_all()
            edit_win.destroy()

        tk.Button(edit_win, text="ذخیره تغییرات", command=save_edit).grid(row=4, column=0, columnspan=2, pady=5)

    def delete_student(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("هشدار", "لطفا یک یا چند رکورد انتخاب کنید.")
            return

        confirm = messagebox.askyesno("تایید حذف", "آیا مطمئن هستید؟")
        if confirm:
            students = load_students()
            for sel in selected:
                values = self.tree.item(sel, "values")
                students = [s for s in students if s != list(values)]
            save_students(students)
            self.load_all()

    def delete_all_students(self):
        confirm = messagebox.askyesno("تایید حذف", "آیا مطمئن هستید که می‌خواهید همه دانشجویان حذف شوند؟")
        if confirm:
            save_students([])  # فایل CSV رو خالی می‌کنه
            self.load_all()


# ------------------ اجرای برنامه ------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManager(root)
    root.mainloop()
