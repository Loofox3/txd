import tkinter as tk
from tkinter import ttk, messagebox

from database import Database
import queries


class App:
    def __init__(self, root):
        self.root = root
        self.database = Database()

        self.root.title("Работа с базой данных")
        self.root.geometry("1100x650")

        self.create_interface()

    def create_interface(self):
        title_label = tk.Label(
            self.root,
            text="Приложение для работы с базой данных",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)

        self.create_input_block()
        self.create_button_block()
        self.create_result_block()

    def create_input_block(self):
        input_frame = tk.LabelFrame(
            self.root,
            text="Параметры запросов",
            padx=10,
            pady=10
        )
        input_frame.pack(fill="x", padx=10, pady=5)

        tk.Label(input_frame, text="Месяц зарплаты:").grid(row=0, column=0, sticky="w")
        self.month_entry = tk.Entry(input_frame, width=20)
        self.month_entry.insert(0, "2024-01")
        self.month_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Год:").grid(row=0, column=2, sticky="w")
        self.year_entry = tk.Entry(input_frame, width=20)
        self.year_entry.insert(0, "2024")
        self.year_entry.grid(row=0, column=3, padx=5, pady=5)

        tk.Label(input_frame, text="Клиент:").grid(row=1, column=0, sticky="w")
        self.client_entry = tk.Entry(input_frame, width=20)
        self.client_entry.insert(0, "ООО Ромашка")
        self.client_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(input_frame, text="Сотрудник:").grid(row=1, column=2, sticky="w")
        self.employee_entry = tk.Entry(input_frame, width=20)
        self.employee_entry.insert(0, "Петров П.П.")
        self.employee_entry.grid(row=1, column=3, padx=5, pady=5)

    def create_button_block(self):
        button_frame = tk.LabelFrame(
            self.root,
            text="Запросы",
            padx=10,
            pady=10
        )
        button_frame.pack(fill="x", padx=10, pady=5)

        tk.Button(
            button_frame,
            text="1. Зарплата на руки за месяц",
            width=35,
            command=self.show_salary_for_month
        ).grid(row=0, column=0, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="2. Годовой доход сотрудников",
            width=35,
            command=self.show_annual_income
        ).grid(row=0, column=1, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="3. Сумма сделок с клиентом",
            width=35,
            command=self.show_client_deals_sum
        ).grid(row=0, column=2, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="4. Прибыль сотрудника за год",
            width=35,
            command=self.show_employee_profit
        ).grid(row=1, column=0, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="Выполнить все 4 запроса",
            width=35,
            command=self.show_all_queries
        ).grid(row=1, column=1, padx=5, pady=5)

        tk.Button(
            button_frame,
            text="Проверить подключение",
            width=35,
            command=self.check_connection
        ).grid(row=1, column=2, padx=5, pady=5)

    def create_result_block(self):
        self.result_frame = tk.LabelFrame(
            self.root,
            text="Результат выполнения запроса",
            padx=10,
            pady=10
        )
        self.result_frame.pack(fill="both", expand=True, padx=10, pady=10)

    def clear_result_block(self):
        for widget in self.result_frame.winfo_children():
            widget.destroy()

    def create_table(self, parent, columns, rows):
        table = ttk.Treeview(parent, columns=columns, show="headings")

        for column in columns:
            table.heading(column, text=column)
            table.column(column, width=160, anchor="center")

        for row in rows:
            table.insert("", "end", values=[str(value) for value in row])

        vertical_scroll = ttk.Scrollbar(parent, orient="vertical", command=table.yview)
        horizontal_scroll = ttk.Scrollbar(parent, orient="horizontal", command=table.xview)

        table.configure(
            yscrollcommand=vertical_scroll.set,
            xscrollcommand=horizontal_scroll.set
        )

        table.grid(row=0, column=0, sticky="nsew")
        vertical_scroll.grid(row=0, column=1, sticky="ns")
        horizontal_scroll.grid(row=1, column=0, sticky="ew")

        parent.grid_rowconfigure(0, weight=1)
        parent.grid_columnconfigure(0, weight=1)

    def show_result(self, title, columns, rows):
        self.clear_result_block()

        title_label = tk.Label(
            self.result_frame,
            text=title,
            font=("Arial", 12, "bold")
        )
        title_label.pack(anchor="w", pady=5)

        table_frame = tk.Frame(self.result_frame)
        table_frame.pack(fill="both", expand=True)

        if rows:
            self.create_table(table_frame, columns, rows)
        else:
            tk.Label(
                table_frame,
                text="Данные не найдены."
            ).pack(pady=20)

    def show_several_results(self, results):
        self.clear_result_block()

        notebook = ttk.Notebook(self.result_frame)
        notebook.pack(fill="both", expand=True)

        for title, columns, rows in results:
            tab = tk.Frame(notebook)
            notebook.add(tab, text=title)

            if rows:
                self.create_table(tab, columns, rows)
            else:
                tk.Label(tab, text="Данные не найдены.").pack(pady=20)

    def execute_and_show(self, title, query, params):
        try:
            columns, rows = self.database.fetch_all(query, params)
            self.show_result(title, columns, rows)

        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    def get_month(self):
        month_value = self.month_entry.get().strip()

        if not month_value:
            messagebox.showerror("Ошибка", "Введите месяц в формате YYYY-MM.")
            return None

        if len(month_value) != 7 or month_value[4] != "-":
            messagebox.showerror("Ошибка", "Месяц должен быть в формате YYYY-MM, например 2024-01.")
            return None

        return month_value

    def get_year(self):
        year_value = self.year_entry.get().strip()

        try:
            return int(year_value)

        except ValueError:
            messagebox.showerror("Ошибка", "Год должен быть числом, например 2024.")
            return None

    def get_client_name(self):
        client_name = self.client_entry.get().strip()

        if not client_name:
            messagebox.showerror("Ошибка", "Введите название клиента.")
            return None

        return client_name

    def get_employee_name(self):
        employee_name = self.employee_entry.get().strip()

        if not employee_name:
            messagebox.showerror("Ошибка", "Введите ФИО сотрудника.")
            return None

        return employee_name

    def show_salary_for_month(self):
        month_value = self.get_month()

        if month_value is None:
            return

        query, params = queries.salary_for_month(month_value)
        self.execute_and_show("1. Зарплата на руки за месяц", query, params)

    def show_annual_income(self):
        year_value = self.get_year()

        if year_value is None:
            return

        query, params = queries.annual_income(year_value)
        self.execute_and_show("2. Годовой доход сотрудников", query, params)

    def show_client_deals_sum(self):
        client_name = self.get_client_name()

        if client_name is None:
            return

        query, params = queries.client_deals_sum(client_name)
        self.execute_and_show("3. Сумма сделок с заданным клиентом", query, params)

    def show_employee_profit(self):
        employee_name = self.get_employee_name()
        year_value = self.get_year()

        if employee_name is None or year_value is None:
            return

        query, params = queries.employee_profit_for_year(employee_name, year_value)
        self.execute_and_show("4. Прибыль сотрудника за год", query, params)

    def show_all_queries(self):
        month_value = self.get_month()
        year_value = self.get_year()
        client_name = self.get_client_name()
        employee_name = self.get_employee_name()

        if None in (month_value, year_value, client_name, employee_name):
            return

        query_list = [
            (
                "1. Зарплата",
                queries.salary_for_month(month_value)
            ),
            (
                "2. Годовой доход",
                queries.annual_income(year_value)
            ),
            (
                "3. Сделки клиента",
                queries.client_deals_sum(client_name)
            ),
            (
                "4. Прибыль сотрудника",
                queries.employee_profit_for_year(employee_name, year_value)
            )
        ]

        results = []

        try:
            for title, query_data in query_list:
                query, params = query_data
                columns, rows = self.database.fetch_all(query, params)
                results.append((title, columns, rows))

            self.show_several_results(results)

        except Exception as error:
            messagebox.showerror("Ошибка", str(error))

    def check_connection(self):
        success, message = self.database.test_connection()

        if success:
            messagebox.showinfo("Подключение", message)
        else:
            messagebox.showerror("Ошибка подключения", message)