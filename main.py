from utils import calculate_dates, dataframe_data
from google_sheets_handler import google_conf, update_google_sheet
from asana_handler import asana_API_call
from logger import get_logger


def main() -> int:
    """
    Main function to execute the script.
    It calls the Asana API and updates the Google Sheet with the results.
    """

    logger = get_logger(__name__)
    try:
        logger.info("="*60)
        logger.info("Starting Asana API processing application")
        logger.info("="*60)

        # Get date configurations
        execution_date, previous_month, first_day_previous_month, last_day_previous_month = calculate_dates()

        sheet = google_conf(previous_month, execution_date)

        dataFrame = asana_API_call(last_day_previous_month, first_day_previous_month)  # Call Asana API and get DataFrame
        data, total_wts, df_length = dataframe_data(dataFrame)
        update_google_sheet(sheet, data, total_wts, df_length)  # Update Google Sheet with the results

        logger.info("Asana API processing completed successfully. Data has been uploaded to Google Sheets.")
        return 0
    except Exception as e:
        logger.error(f"An error occurred: {e}")
        return 1

if __name__ == "__main__":
    main()