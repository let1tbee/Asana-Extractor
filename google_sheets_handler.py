import gspread
from config import SHEET_URL, SCOPES
from google_auth import get_creds
from utils import convert_minutes
from gspread_formatting import set_column_width
from logger import get_logger

logger = get_logger(__name__)

def google_conf(previous_month: str, execution_date: str) -> object:
    """
    Function initializes Google Sheets configuration.
    It creates a new worksheet with the name of the previous month or creates a copy with current date if it already exists.
    It returns the Google Sheet object for further updates.
    Args:
        previous_month: Name of the previous month to create a worksheet.
        execution_date: Current date for creating a copy if the worksheet already exists.
    Returns:
        sheet: Google Sheet object with the new or existing worksheet.
    """
    logger.info("Initializing Google Sheets configuration")
    # Google Sheets client authorization
    try:
    # Google Sheets  client authorization
        client = gspread.authorize(get_creds(SCOPES)) #change to gspread.service_account(filename= ) for service account authorization. get_creds function is not needed in this case.
        sheet = client.open_by_url(SHEET_URL) #choose Google Sheet by URL

        #Create a new worksheet with the name of the previous month or create a copy with current date if it already exists
        try:
            sheet = sheet.add_worksheet(title=previous_month, rows="100", cols="20") #add worksheet with current date as title
            logger.info(f"Worksheet with title '{previous_month}' created successfully.")
        except :
            logger.info(f"Worksheet with title '{previous_month}' already exists. Creating a copy with more accurate date.")
            sheet = sheet.add_worksheet(title=execution_date.strftime('%Y-%m-%d-%H-%M-%S'), rows="100", cols="20") #add worksheet with current date as title
        
        return sheet
    except Exception as e:
        logger.warning(f"Worksheet creation failed or already exists: {e}")


def draw_borders(sheet: object, range_name: str):
    """
    Function to draw borders around the specified range in the Google Sheet.

    Args:
        sheet: Google Sheet object.
        range_name: Range in A1 notation to apply borders.

    """
    sheet.format(range_name, {
        "borders": {
            "top": {"style": "SOLID"},
            "bottom": {"style": "SOLID"},
            "left": {"style": "SOLID"},
            "right": {"style": "SOLID"}
        }
    })
def format_header(sheet: object, header_range: str):
    """
    Function to format the header of the Google Sheet.
    It makes the header bold and center-aligned.

    Args:
        sheet: Google Sheet object.
        header_range: Range in A1 notation for the header to format.
    """
    sheet.format(header_range, {
        "horizontalAlignment": "CENTER",
        "textFormat": {
            "bold": True
        }
    })

def update_google_sheet(sheet: object, data: list, total_wts: int, df_length: int):
    """
    Function to update Google Sheet with the Asana task data and format it.

    Args:
        sheet: Google Sheet object.
        data: List of lists containing the data to update the sheet.
        total_wts: Total WTS value to update in the sheet.
        df_length: Length of the DataFrame to determine where to place totals.
    """
    logger.info("Updating Google Sheet with Asana task data")
    # Update the sheet with data
    try:
        sheet.update(
            range_name='A1',
            values=data,
            value_input_option='USER_ENTERED'
        )
        sheet.update_cell((df_length + 3), 7, 'Total WTS, m')
        sheet.update_cell((df_length + 4), 7, 'Total WTS, h')
        sheet.update_cell((df_length + 3), 8, str(total_wts))
        sheet.update_cell((df_length + 4), 8, convert_minutes(total_wts))  # Put total wts value in hours to t
    except Exception as e:
        logger.warning(f"Error updating Google Sheet: {e}")
        

    logger.info("Formatting the table in Google Sheet")
    try:
    # Set column widths
        set_column_width(sheet, 'A', 400)

        format_header(sheet, 'A1:H1')  # Format header
        # Add borders to the whole table
        draw_borders(sheet, f'A1:H{df_length + 1}')
        # Format total WTS cells
        format_header(sheet, f'G{df_length + 3}:G{df_length + 4}')  # Format total WTS header
        draw_borders(sheet, f'G{df_length + 3}:H{df_length + 4}')  # Draw borders around total WTS cells
        
    except Exception as e:
        logger.warning(f"Error formatting Google Sheet: {e}")

    logger.info("Google Sheet updated successfully with Asana task data")
