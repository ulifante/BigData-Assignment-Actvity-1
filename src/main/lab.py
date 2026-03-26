import pandas as pd
import sqlite3

def process_data():

    # Loading the transactions data from the CSV file into a pandas DataFrame
    file_path = r"src/data/transactions.csv" 
    df = pd.read_csv(file_path, encoding="utf-8")
    
    # Removing any rows with missing values in the DataFrame (Use dropna or another method)
    df.dropna(inplace=True)  # You can change this to other methods if required

    # Converting the 'TransactionDate' column to a datetime format using pandas
    df["TransactionDate"] = pd.to_datetime(df["TransactionDate"])

    # Setting up a connection to SQLite database and create a table if it doesn't exist
    conn = sqlite3.connect("src/data/transactions.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        product TEXT,
        amount REAL,
        TransactionDate TEXT,
        PaymentMethod TEXT,
        City TEXT,
        Category TEXT
    )
    """)
    
    # TO DO: Insert data into the database
    # Your task: Insert the cleaned DataFrame into the SQLite database. Ensure to replace the table if it already exists.
    df.to_sql("transactions", conn, if_exists="replace", index=False)

    # Example Queries - Write SQL queries based on the instructions below

    # TO DO: Query for Top 5 Most Sold Products
    # Your task: Write an SQL query to find the top 5 most sold products based on transaction count.
    cursor.execute("SELECT product, COUNT(*) as transaction_count FROM transactions GROUP BY product ORDER BY transaction_count DESC LIMIT 5")
    print("\nTop 5 Most Sold Products:")
    print("Product - Number of Transactions")
    for row in cursor:
        print(row)

    # TO DO:  Query for Monthly Revenue Trend
    # Your task: Write an SQL query to find the total revenue per month.
    cursor.execute("SELECT STRFTIME('%m',TransactionDate) AS month, ROUND(SUM(amount), 2) AS month_revenue FROM transactions GROUP BY month")
    print("\nMonthly Revenue Trend:")
    print("Month - Revenue")
    for row in cursor:
        print(row)

    # TO DO:  Query for Payment Method Popularity
    # Your task: Write an SQL query to find the popularity of each payment method used in transactions.
    cursor.execute("SELECT PaymentMethod, COUNT(*) AS paymentMethod_count FROM transactions GROUP BY PaymentMethod ORDER BY paymentMethod_count DESC")
    print("\nPayment Method Popularity:")
    print("Payment Method - Number of Transactions")
    for row in cursor:
        print(row)


    # TO DO:  Query for Top 5 Cities with Most Transactions
    # Your task: Write an SQL query to find the top 5 cities with the most transactions.
    cursor.execute("SELECT City, COUNT(*) as city_count FROM transactions GROUP BY City ORDER BY city_count DESC LIMIT 5")
    print("\nTop 5 Cities with Most Transactions:")
    print("City - Number of Transactions")
    for row in cursor:
        print(row)


    # TO DO:  Query for Top 5 High-Spending Customers
    # Your task: Write an SQL query to find the top 5 customers who spent the most in total.
    cursor.execute("SELECT CustomerID, ROUND(SUM(amount), 2) AS total_spending FROM transactions GROUP BY CustomerID ORDER BY total_spending DESC LIMIT 5")
    #print(cursor.fetchall())
    print("\nTop 5 High-Spending Customers:")
    print("CustomerID - TotalSpending")
    for row in cursor:
        print(row)

  
    # TO DO:  Query for Top Spending Customers in Each City
    # Your task: Write an SQL query to find the top spending customer in each city using subqueries.
    cursor.execute("""SELECT City, CustomerID, MAX(total_spending)
                    FROM (SELECT City, CustomerID, ROUND(SUM(amount), 2) AS total_spending
                          FROM transactions
                          GROUP BY City, CustomerID)
                    GROUP BY City""")
    print("\nTop Spending Customers in Each City:")
    print("City - CustomerID - TotalSpending")
    for row in cursor:
        print(row)


    # Step 8: Close the connection
    # Your task: After all queries, make sure to commit any changes and close the connection
    conn.commit()
    conn.close()
    print("\n✅ Data Processing & Advanced Analysis Completed Successfully!")

if __name__ == "__main__":
    process_data()
