
# Asana tasks with Google Sheets Integration

A robust Python application that automatically extracts completed tasks from Asana and generates monthly reports in Google Sheets. Perfect for teams tracking work time savings (WTS) and productivity metrics.

## 🚀 Features

- **Automated Monthly Reporting**: Generates reports for the previous month's completed tasks retrieved from Asana
- **Custom Metrics Calculation**: Calculates Work Time Savings (WTS) based on task metrics
- **Data Visualization**: Formats Google Sheets with proper styling, hyperlinks, and totals
- **Error Handling**: Comprehensive logging and exception handling
- **OAuth Authentication**: Secure Google API authentication with token management

## 📋 Prerequisites

- Python 3.13+
- Asana account with API access
- Google account with Sheets API enabled

## 🔧 Installation

1. Clone the repository:

```bash
git clone https://github.com/let1tbee/Asana-Extractor
cd Asana-Extractor
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file with your credentials (see `.env.example` for required fields):

```bash
# Asana credentials
ASANA_ACCESS_TOKEN=your_asana_token
PROJECT_ID=your_project_id
WORKSPACE_ID=your_workspace_id

# Custom field IDs
TTF_ID=your_ttf_field_id
PROCESS_EXECUTION_TIME_ID=your_process_time_field_id
ITERATIONS_ID=your_iterations_field_id

# Google Sheets
SHEET_URL=your_google_sheet_url
```

4. Set up Google API credentials:
   - Go to [Google Cloud Console](https://console.cloud.google.com/)
   - Create a new project and enable Google Sheets API
   - Create OAuth credentials and download as `credentials.json`
   - Place `credentials.json` in the project root directory

## 🚀 Usage

Run the main script:

```bash
python main.py
```

The script will:
1. Calculate the date range for the previous month
2. Authenticate with Google Sheets API
3. Create a new worksheet in your Google Sheet
4. Fetch completed tasks from Asana for the previous month
5. Calculate metrics including Work Time Savings (WTS)
6. Format and update the Google Sheet with the results

## 📊 Data Flow

```
Asana API → Extract Task Data → Calculate Metrics → Google Sheets API → Formatted Report
```

## 📚 Project Structure

- `main.py` - Main script that orchestrates the entire process
- `asana_handler.py` - Handles Asana API calls and data processing
- `google_auth.py` - Google OAuth2 authentication
- `google_sheets_handler.py` - Google Sheets API interactions
- `utils.py` - Utility functions for data processing
- `config.py` - Configuration variables
- `logger.py` - Logging configuration

## 📊 Sample Output

The application generates a Google Sheet file with tasks. Google sheet example could be found in 'Asana_extractor_example.xlsx'

<img width="1280" height="466" alt="зображення" src="https://github.com/user-attachments/assets/200ecb51-fba2-478d-b17a-f3bbb43c0c20" />


## 📝 Logging

All operations are logged to:
- **Console** - basic information and errors
- **Log files** - detailed information in the `logs/` directory

Log file format: `logs_YYYYMMDD.log`

## 🔒 Security

- OAuth 2.0 authentication for Google API
- All sensitive data is stored in the .env file
- The .env file is added to .gitignore
- Token caching for efficient authentication

---

⭐ If you found this project helpful, please give it a star on GitHub!
