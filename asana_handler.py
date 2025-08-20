import asana
import pandas as pd
from asana.rest import ApiException
from config import ASANA_ACCESS_TOKEN, PROJECT_ID, WORKSPACE_ID, TTF_ID, PROCESS_EXECUTION_TIME_ID, ITERATIONS_ID, END, START
from utils import convert_minutes
from logger import get_logger

logger = get_logger(__name__)

def asana_API_call(last_day_previous_month: str, first_day_previous_month: str) -> pd.DataFrame:
    """
    Function to call Asana API and return the dataframe.
    Asana API is called to search tasks in a workspace with specified filters.
    It is based on detailed Asana search and filters tasks that are completed within the specified date range and have iterations field not empty.
    Args:
        last_day_previous_month, first_day_previous_month: Dates to filter tasks by completion date.

    Returns:
        df: pandas DataFrame with tasks details.
    """
    configuration = asana.Configuration()
    configuration.access_token = ASANA_ACCESS_TOKEN
    api_client = asana.ApiClient(configuration)

    # create an instance of the Asana API class 
    # and provide list of tasks within specified days and itterations fields is not empty
    logger.info("Calling Asana API to fetch tasks...")
    try:
        tasks_api_instance = asana.TasksApi(api_client)
        if END and START:
            opts = {
                #'assignee.any': USER_ID, # str | Uncomment if you want to filter tasks by assignee. Comma-separated list of user IDs.
                'projects.all': PROJECT_ID, # str | Comma-separated list of project IDs
                'completed_on.before': END, # date | ISO 8601 date string
                'completed_on.after': START, # date | ISO 8601 date string
                'completed': True, # bool | Filter to completed tasks
                'sort_ascending': True, # bool | Default `false`
                'opt_fields': "name,custom_fields", # list[str] | This endpoint returns a resource which excludes some properties by default. To include those optional properties, set this query parameter to a comma-separated list of the properties you wish to include.
            }
            opts['custom_fields.1202681990870295.greater_than'] = 0 # Filter to tasks with iterations field is not empty
        else:
            opts = {
                'projects.all': PROJECT_ID, # str | Comma-separated list of project IDs
                'completed_on.before': last_day_previous_month, # date | ISO 8601 date string
                'completed_on.after': first_day_previous_month, # date | ISO 8601 date string
                'completed': True, # bool | Filter to completed tasks
                'sort_ascending': True, # bool | Default `false`
                'opt_fields': "name,custom_fields", # list[str] | This endpoint returns a resource which excludes some properties by default. To include those optional properties, set this query parameter to a comma-separated list of the properties you wish to include.
            }
            opts['custom_fields.1202681990870295.greater_than'] = 0

        # Search tasks in a workspace
        api_response = tasks_api_instance.search_tasks_for_workspace(WORKSPACE_ID, opts)
        results = []

        logger.info("Successfully fetched tasks from Asana API.")
        if  api_response:
            for task in api_response:
                name = task.get('name', '')
                task_ID = task.get('gid', '')
                link_for_sheets = f'https://app.asana.com/1/{WORKSPACE_ID}/project/{PROJECT_ID}/task/{task_ID}'
                custom_value_ttf = None
                custom_value_process_execution_time = None
                custom_value_iterations = None
                wts = None


                for field in task.get('custom_fields', []):
                    if field.get('gid') == TTF_ID:
                        custom_value_ttf = field.get('number_value')

                    if field.get('gid') == PROCESS_EXECUTION_TIME_ID:
                        custom_value_process_execution_time = field.get('number_value')
                    
                    if field.get('gid') == ITERATIONS_ID:
                        custom_value_iterations = field.get('number_value')
                
                    if (custom_value_process_execution_time is not None and custom_value_iterations is not None):
                        wts = custom_value_process_execution_time * custom_value_iterations
                    elif(custom_value_ttf is not None and custom_value_iterations is not None):
                        wts = custom_value_ttf * custom_value_iterations
                    else:
                        wts = None

                results.append({'Task Name': f'=HYPERLINK("{link_for_sheets}","{name}")','Description' : None, 'Short Name' : None, 'Time to Freed Up, m': custom_value_ttf, 'Process Execution Time, m': custom_value_process_execution_time, 'Iterations per Month': custom_value_iterations, 'WTS, m': wts, 'WTS, h': convert_minutes(wts)})

            # Convert results to DataFrame and update Google Sheet 
            df = pd.DataFrame(results)

            logger.info("Dataframe created successfully.")
            return df

    except ApiException as e:
        logger.warning(f"Asana API exception: {e}")
        raise

    except Exception as e:
        logger.warning(f"Unexpected error in Asana API call: {e}")
        raise
