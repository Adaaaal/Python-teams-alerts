"""Send Microsoft Teams alerts when SQL Server returns rows to review.

Configuration is read from environment variables so credentials and webhook
URLs are not committed to GitHub. See `.env.example` for the expected names.
"""

import os

import pyodbc
import requests


WEBHOOK_URL = os.getenv("POWER_AUTOMATE_WEBHOOK_URL", "")
DB_SERVER = os.getenv("DB_SERVER", "DB Server")
DB_NAME = os.getenv("DB_NAME", "DB")
DB_USERNAME = os.getenv("DB_USERNAME", "")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_DRIVER = os.getenv("DB_DRIVER", "SQL Server")

TABLES = [
        "[DB].[dbo].[table]",
]


def build_connection_string():
        if DB_USERNAME and DB_PASSWORD:
                    return (
                                    f"DRIVER={{{DB_DRIVER}}};"
                                    f"SERVER={DB_SERVER};"
                                    f"DATABASE={DB_NAME};"
                                    f"UID={DB_USERNAME};"
                                    f"PWD={DB_PASSWORD};"
                    )
                return (
                            f"DRIVER={{{DB_DRIVER}}};"
                            f"SERVER={DB_SERVER};"
                            f"DATABASE={DB_NAME};"
                            "Trusted_Connection=yes;"
                )


def get_data_from_table(table):
        query = f"""
                SELECT TOP 10 Column1, Column2
                        FROM {table}
                                WHERE 1 = 0
                                    """
    with pyodbc.connect(build_connection_string()) as conn:
                cursor = conn.cursor()
                cursor.execute(query)
                return cursor.fetchall()


def build_adaptive_card(var1, var2):
        return {
            "attachments": [
                            {
                                                "contentType": "application/vnd.microsoft.card.adaptive",
                                                "content": {
                                                                        "type": "AdaptiveCard",
                                                                        "version": "1.2",
                                                                        "body": [
                                                                                                    {
                                                                                                                                    "type": "TextBlock",
                                                                                                                                    "text": "**🚨 Alerta de conexión:**",
                                                                                                                                    "weight": "Bolder",
                                                                                                                                    "size": "Medium",
                                                                                                        },
                                                                                                    {
                                                                                                                                    "type": "TextBlock",
                                                                                                                                    "text": f"Valor 1: {var1}",
                                                                                                                                    "weight": "Lighter",
                                                                                                                                    "size": "Small",
                                                                                                                                    "wrap": True,
                                                                                                        },
                                                                                                    {
                                                                                                                                    "type": "TextBlock",
                                                                                                                                    "text": f"Valor 2: {var2}",
                                                                                                                                    "weight": "Lighter",
                                                                                                                                    "size": "Small",
                                                                                                                                    "wrap": True,
                                                                                                        },
                                                                        ],
                                                },
                            }
            ]
}


def send_alert(var1, var2):
        if not WEBHOOK_URL:
                    raise ValueError("Missing POWER_AUTOMATE_WEBHOOK_URL environment variable")
                response = requests.post(WEBHOOK_URL, json=build_adaptive_card(var1, var2), timeout=30)
    if response.status_code == 202:
                print("✅ Alert sent successfully")
else:
        print(f"❌ Error sending alert: HTTP {response.status_code}")


def main():
        for table in TABLES:
                    results = get_data_from_table(table)
                    if not results:
                                    print("Ok")
                                    continue
                                for row in results:
                                                var1, var2 = row[:2]
                                                send_alert(var1, var2)


if __name__ == "__main__":
        main()
