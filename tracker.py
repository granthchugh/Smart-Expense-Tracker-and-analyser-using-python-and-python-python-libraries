import sqlite3
from datetime import datetime

#DATABASE INITIALIZATION AND SETUP 

def init_db():
    conn =sqlite3.connect('expenses.db')
    cursor=conn.cursor()
    cursor.execute('''
                CREATE TABLE IF NOT EXISTS expenses (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   date TEXT,
                   category TEXT,
                   ammount REAL,
                   description TEXT
                   )
                ''')
    conn.commit()
    conn.close()

#ADDING EXPENSES
def add_expense(date, category, amount, description):
    conn = sqlite3.connect('expenses.db')
    cursor = conn.cursor()
    cursor.execute('''
                   INSERT INTO expenses (date, category, amount, description)
                   VALUES (?, ?, ?, ?)
                   ''', (date, category, amount, description))
    conn.commit()
    conn.close()
    print("Expense Added Successfully!")

#VIEWING EXPENSES
def view_expenses():
    conn=sqlite3.connect('expenses.db')
    cursor=conn.cursor()
    cursor.execute("SELECT *FROM expenses")
    rows=cursor.fetchall()
    conn.close()
    print("All Expenses:")
    print("-"*50)
    for row in rows:
        print(f"ID: {row[0]} |DAte:{row[1]} |category:{row[2]} |Amount:{row[3]} |Description:{row[4]}")
    print("-"*60)

#INTEGRATING NUMPY AND PANDAS FOR ANALYSIS AND STATISTICS SUMMARY

import pandas as pd
import numpy as np

#loading data into pandas
def load_def():
    conn=sqlite3.connect('expenses.db')
    df=pd.read_sql_query("SELECT * FROM expeneses", conn)
    conn.close()
    return df

#CREATINF STATISTICAL SPENDING SUMMARY
def spending_summary():
    df= load_data()
    if df.empty:
        print(" No expense found to analyze!")
        return
    print("category-wise spending summary:")
    summary=df.groupby("category")["ammount"].sum().sort_values(ascending=False)
    print (summary)
    print("Montly Spending Summary:")
    df['date']=pd.to_datetime(df['date'])
    montly=df.groupby(df['date'].dt.to_period("M"))["ammount"].sum()
    print(montly)
    print("-"*50)

#ADDING AI-POWERED INSIGHTS
def ai_spending_insights():
    df= load_data()
    if df.empty:
        print("No expense found to analyze!")
        return
    df['date']=pd.to_datetime(df['date'])
    recent=df[df['date']>pd.Timestap.now()-pd.Timedelta(days=30)]

    total_spent=recent['ammount'].sum()
    top_category=recent.groupby('date')['amount'].sum().idxmax()
    avg_daily=np.round(recent.groupby('date')['amount'].sum().mean(),2)
    print("AI-Powered Spending Insights (Last 30 Days):")
    print(f"Total Money Spent: Rs.{total_spent}")
    print(f"Top Spending Category: {top_category}")
    print(f"Average Daily spending: Rs.{avg_daily}")

    if avg_daily>(total_spent/25):
        print("Insight: Your average daily spending is higher than usual. Consider reviewing your expenses.")
    else:
        print("Insight: Your average daily spending is within a healthy range. Keep it up!")

#CLI INTERFACE
def main():
    init_db()
    while True:
        print("\nSmart Expense Tacker")
        print("Welcome to Smart Expense Tracker! Please Choose an Option From Below:")
        print("1. Add Expense")
        print("2. View All expenses")
        print("3.AI Spending Insights")
        print("4. Exit")   
        choice=input("Enter your choice(1-4): ")
        if choice =='1':
            date=input("Enter date(YYYY-MM-DD) or leave blank for today: ")
            if not date:
                date=datetime.now().strftime("%Y-%m-%d")
            category=input("Enter category(Food, Transport, Utilities, etc.): ")
            amount=float(input("Enter amount: "))
            description=input("Enter description(optional): ")
            add_expense(date, category, amount, description)
        elif choice =='2':
            view_expenses()
        elif choice=='4':
            print("Exiting Smart Expense Tracker. Goodbye!")
            break
        elif choice=='3':
            ai_spending_insights()
        else:
            print("Invalid choice. Please try again.")
