def salary_for_month(month_value):
    """
    Рассчитать сумму заработной платы «на руки» для всех сотрудников за месяц.
    month_value должен быть в формате: '2024-01'
    """

    query = """
        SELECT 
            e.full_name AS "Сотрудник",
            TO_CHAR(p.date, 'YYYY-MM') AS "Месяц",
            p.gross_amount AS "Начислено",
            p.tax_amount AS "Налоги",
            (p.gross_amount - p.tax_amount) AS "На руки"
        FROM payroll p
        JOIN employee e ON p.id_employee = e.id_employee
        WHERE TO_CHAR(p.date, 'YYYY-MM') = %s
        ORDER BY e.full_name;
    """

    params = (month_value,)

    return query, params


def annual_income(year_value):
    """
    Рассчитать годовой доход сотрудников.
    """

    query = """
        SELECT 
            e.full_name AS "Сотрудник",
            EXTRACT(YEAR FROM p.date)::INTEGER AS "Год",
            SUM(p.gross_amount - p.tax_amount) AS "Годовой доход"
        FROM payroll p
        JOIN employee e ON p.id_employee = e.id_employee
        WHERE EXTRACT(YEAR FROM p.date) = %s
        GROUP BY e.full_name, EXTRACT(YEAR FROM p.date)
        ORDER BY e.full_name;
    """

    params = (year_value,)

    return query, params


def client_deals_sum(client_name):
    """
    Рассчитать сумму сделок с определенным клиентом.
    """

    query = """
        SELECT 
            c.full_name AS "Клиент",
            SUM(d.deal_amount) AS "Сумма сделок"
        FROM deal d
        JOIN client c ON d.id_client = c.id_client
        WHERE c.full_name ILIKE %s
        GROUP BY c.full_name
        ORDER BY c.full_name;
    """

    params = (f"%{client_name}%",)

    return query, params


def employee_profit_for_year(employee_name, year_value):
    """
    Рассчитать, сколько прибыли принес сотрудник за год.
    """

    query = """
        SELECT 
            e.full_name AS "Сотрудник",
            EXTRACT(YEAR FROM d.deal_date)::INTEGER AS "Год",
            SUM(d.profit) AS "Прибыль за год"
        FROM deal d
        JOIN employee e ON d.id_employee = e.id_employee
        WHERE e.full_name ILIKE %s
          AND EXTRACT(YEAR FROM d.deal_date) = %s
        GROUP BY e.full_name, EXTRACT(YEAR FROM d.deal_date)
        ORDER BY e.full_name;
    """

    params = (f"%{employee_name}%", year_value)

    return query, params