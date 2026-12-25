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
              - - `pyodbc`
                - - `requests`
                  - - Power Automate webhooks
                    - - Microsoft Teams Adaptive Cards
                     
                      - ## Setup
                     
                    - Install the dependencies:
                  - ```bash
                  pip install -r requirements.txt
                  ```

                  Set the environment variables listed in `.env.example`:

                  - `POWER_AUTOMATE_WEBHOOK_URL`: your Power Automate webhook URL
                  - `DB_SERVER`: your SQL Server name
                  - `DB_NAME`: your database name
                  - `DB_USERNAME` and `DB_PASSWORD`: optional SQL login credentials
                  - `DB_DRIVER`: ODBC driver name, for example `SQL Server`

                  If `DB_USERNAME` and `DB_PASSWORD` are empty, the script uses Windows authentication.

                  Then update `TABLES` and the example query in `teams_alerts.py` with the table and condition you want to monitor.

                  ## Run

                  ```bash
                  python teams_alerts.py
                  ```

                  ## Notes

                  This repository contains a sanitized example. Real webhook URLs, server names, database names, credentials, and internal queries should stay out of GitHub.

                  ## Roadmap

                  - Add logging
                  - - Support multiple alert rules
                    - - Schedule checks with Windows Task Scheduler or a background service
                      - 
