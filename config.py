"""
File to add configurations and variables
"""
import os
from dotenv import load_dotenv

load_dotenv()


# personal Asana token
ASANA_ACCESS_TOKEN = os.getenv("ASANA_ACCESS_TOKEN")
# Asana project ID
PROJECT_ID = os.getenv("PROJECT_ID")    
USER_ID = os.getenv("USER_ID")  # Asana user ID
# Asana workspace ID        
WORKSPACE_ID = os.getenv("WORKSPACE_ID")
# Asana custom field IDs
TTF_ID = os.getenv("TTF_ID")  # Time to Finish custom field ID
PROCESS_EXECUTION_TIME_ID = os.getenv("PROCESS_EXECUTION_TIME_ID")  # Process Execution Time custom field ID
ITERATIONS_ID = os.getenv("ITERATIONS_ID")  # Iterations custom field ID
SHEET_URL = os.getenv("SHEET_URL")  # Google Sheet URL

# Google Sheets API scopes
SCOPES = [
        "https://www.googleapis.com/auth/spreadsheets",
        "https://www.googleapis.com/auth/drive"
    ]

# dates for testing purposes. Uncomment and set to specific date to test with specific dates
START = None 
#START =  '2025-07-01' 
# dates for testing purposes. Uncomment and set to specific date to test with specific dates
END = None 
#END = '2025-07-31' 
