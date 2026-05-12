from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
import uvicorn
import psycopg2
from psycopg2.extras import RealDictCursor

app = FastAPI(title="Финансовый трекер")
templates = Jinja2Templates(directory="templates")

# Параметры подключения к БД
DB_CONFIG = {
    "dbname": "financial_tracker",
    "user": "postgres",
    "password": "1234",          # ← твой пароль
    "host": "localhost",
    "port": "5432"
}

def get_db_connection():
    return psycopg2.connect(**DB_CONFIG, cursor_factory=RealDictCursor)


# Чистые функции для юнит-тестов
def calculate_balance(transactions):
    return sum(t["amount"] for t in transactions)

def calculate_income(transactions):
    return sum(t["amount"] for t in transactions if t.get("amount", 0) > 0)

def calculate_expense(transactions):
    return sum(abs(t["amount"]) for t in transactions if t.get("amount", 0) < 0)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT * FROM transactions ORDER BY created_at DESC")
    transactions = cur.fetchall()
    
    cur.execute("""
        SELECT 
            COALESCE(SUM(amount) FILTER (WHERE amount > 0), 0) as income,
            COALESCE(SUM(ABS(amount)) FILTER (WHERE amount < 0), 0) as expense
        FROM transactions
    """)
    stats = cur.fetchone()
    
    total_income = float(stats['income'])
    total_expense = float(stats['expense'])
    balance = total_income - total_expense

    cur.close()
    conn.close()

    return templates.TemplateResponse("index.html", {
        "request": request,
        "balance": balance,
        "total_income": total_income,
        "total_expense": total_expense,
        "transactions": transactions
    })


@app.post("/add")
async def add_transaction(
    request: Request,
    amount: float = Form(...),
    type: str = Form(...),
    description: str = Form("")
):
    conn = get_db_connection()
    cur = conn.cursor()
    
    real_amount = amount if type == "income" else -amount
    cur.execute(
        "INSERT INTO transactions (amount, type, description) VALUES (%s, %s, %s)",
        (real_amount, type, description or "Без описания")
    )
    conn.commit()
    cur.close()
    conn.close()
    
    return RedirectResponse("/", status_code=303)


@app.post("/delete/{idx}")
async def delete_transaction(request: Request, idx: int):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM transactions WHERE id = %s", (idx,))
    conn.commit()
    cur.close()
    conn.close()
    return RedirectResponse("/", status_code=303)


@app.post("/clear")
async def clear_all(request: Request):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM transactions")
    conn.commit()
    cur.close()
    conn.close()
    return RedirectResponse("/", status_code=303)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)