import datetime
import pandas as pd
from dateutil.relativedelta import relativedelta

def calculate_dates() -> tuple[datetime.datetime, str, str, str]:
    """
    Calculate the execution date and date ranges for the previous month.
    Returns:
        tuple: (execution_date, previous_month, first_day_previous_month, last_day_previous_month)
    """
    execution_date = datetime.datetime.now()
    previous_month = (execution_date - relativedelta(months=1)).strftime('%B %Y')
    first_day_previous_month = (execution_date.replace(day=1) - datetime.timedelta(days=1)).replace(day=1).strftime('%Y-%m-%d')
    last_day_previous_month = (execution_date.replace(day=1) - datetime.timedelta(days=1)).strftime('%Y-%m-%d')
    
    return execution_date, previous_month, first_day_previous_month, last_day_previous_month

def convert_minutes(total_minutes: int) -> str:
    """
    Function to convert total minutes to hours and minutes format
    Args:
        total_minutes (int): Total minutes to convert.
    Returns:
        str: Formatted string in "Xh Ym" format where X is hours and Y is minutes.
    """
    if total_minutes is None or total_minutes == 0:
        return "0h 0m"

    hours = total_minutes // 60
    minutes = total_minutes % 60
    return f"{hours}h {minutes}m"

def dataframe_data(dataFrame: pd.DataFrame) -> tuple[list, float, int]:
    """
        Function to calculate total WTS and length of DataFrame.
        Args:
            dataFrame: pandas DataFrame.
        Returns:
            data: List of lists containing the data to update the sheet.
            total_wts: Total WTS value to update in the sheet.
            df_length: Length of the DataFrame to determine where to place totals.
        """
    if dataFrame.empty:
        return [[], []], 0.0, 0

    total_wts = dataFrame['WTS, m'].sum()  # Calculate total WTS
    df_length = len(dataFrame)  # Get length of DataFrame
    data = [dataFrame.columns.values.tolist()] + dataFrame.values.tolist()
    return data, total_wts, df_length