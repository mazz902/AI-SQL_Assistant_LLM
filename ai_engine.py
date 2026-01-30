import sqlite3
import ollama

client = ollama.Client(host='http://host.docker.internal:11434')

def execute_query(sql_query):
    try:
        conn = sqlite3.connect('store.db')
        cursor = conn.cursor()
        cursor.execute(sql_query)
        results = cursor.fetchall()
        conn.close()
        return results
    except Exception as e:
        return f'error sql: {e}'

def ask_database(user_question):
    context = """
    You are a SQL expert.
    Database Schema:
    1. Table: products (id, name, category, price)
    2. Table: sales (sale_id, product_id, quantity, sale_date)
    Relationships: sales.product_id -> products.id
    Task: Convert natural language to SQL. Output ONLY SQL code. No explanation.
    """
    full_prompt = f"{context}\nUser question: {user_question}\nSQL:"
    response = client.generate(model='llama3.1', prompt=full_prompt)
    sql_command = response['response'].strip().split(';')[0] + ';'
    return sql_command
if __name__ == "__main__":
    print("\n--- 🤖 Welcome to AI-SQL Chat ---")
    print("Type 'exit' to close the program.")
    
    while True:
        user_input = input("\n💬 Ask a question: ")
        
        if user_input.lower() in ['exit', 'quit']:
            print('Good bye! 👋')
            break
        try:
            generated_sql = ask_database(user_input)
            print(f'💻 Generated SQL: {generated_sql}')
            
            data = execute_query(generated_sql)
            
            if not data or "error" in str(data):
                print("📊 Results: No data found or error occurred.")
            else:
                print(f'📊 Results: {data}')
                
        except Exception as e:
            print(f'❌ Error: {e}')