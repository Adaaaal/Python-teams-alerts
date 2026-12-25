# Python Teams Alerts

Send Microsoft Teams alerts from Python when a SQL Server query returns rows that need attention.

This project connects to SQL Server with `pyodbc`, checks one or more tables, and posts an Adaptive Card to a Power Automate webhook so the alert appears in Microsoft Teams.

## How it works

1. Python connects to SQL Server.
2. 2. A query checks for records that match an alert condition.
   3. 3. If rows are found, Python builds an Adaptive Card message.
      4. 4. The card is sent to Power Automate through a webhook.
         5. 5. Power Automate posts the alert in Microsoft Teams.
           
            6. ## Tech stack
           
         6. - Python
            - - SQL Server
              - - pyodbc
                - - requests
                  - - Power Automate webhooks
                    - - Microsoft Teams Adaptive Cards
                     
                      - ## Setup
                     
                    - Install the dependencies:
                  - ```bash
                  pip install pyodbc requests
                  ```

                  Then update the placeholders in `Teams alerts.py`:

                  - `webhook_url`: your Power Automate webhook URL
                  - `server`: your SQL Server name
                  - `database`: your database name
                  - `username` and `password`: only if you are not using Windows authentication
                  - `tables`: the tables you want to monitor
                  - The SQL query inside `get_data_from_table`
                  - The Adaptive Card text for your alert message

                  ## Run

                  ```bash
                  python "Teams alerts.py"
                  ```

                  If the query returns rows, an alert is sent to Teams. If no rows are returned, the script prints `Ok`.

                  ## Notes

                  This is a sanitized example. Real server names, database names, credentials, webhook URLs, table names, and business rules were replaced with placeholders.

                  Do not commit real credentials or webhook URLs to GitHub. For a production version, move secrets to environment variables or a local `.env` file that is ignored by Git.

                  ## Roadmap

                  - Move configuration to environment variables
                  - - Add a `requirements.txt` file
                    - - Add logging instead of console prints
                      - - Support multiple alert rules
                        - - Schedule the script with Windows Task Scheduler or a background service
                          - 
