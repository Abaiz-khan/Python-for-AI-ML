from dotenv import load_dotenv
import os

load_dotenv()  # in this bracket, you can specify the path to your .env file if it's not in the current directory

api_key = os.getenv("API_KEY")
db_host = os.getenv("DB_HOST")
db_port = os.getenv("DB_PORT")
db_user = os.getenv("DB_USER")  

print("API Key:", api_key)
print("Database Host:", db_host)
print("Database Port:", db_port)
print("Database User:", db_user)    