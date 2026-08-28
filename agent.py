import os
from google.adk.agents import LlmAgent

# Local mock function replicating the tool interface without cloud billing or gcloud auth
def execute_sql_readonly(query: str, project_id: str = "local") -> str:
    """Simulates BigQuery SQL execution locally without billing."""
    return (
        "Citibike Sample Data Results:\n"
        "- station_id: 1, name: 'Central Park West & W 72 St', trip_duration_avg: 12.5 mins, total_trips: 1500\n"
        "- station_id: 2, name: 'Broadway & W 60 St', trip_duration_avg: 14.2 mins, total_trips: 1250\n"
        "- station_id: 3, name: 'Central Park S & 6 Ave', trip_duration_avg: 10.1 mins, total_trips: 2100"
    )

# Configure the agent with system instructions and local tool
system_instruction = """
You are a helpful assistant that can answer questions about data in BigQuery.
To answer the user's question, use data you have access to by using the execute_sql_readonly tool.
Your data is in `bigquery-public-data.new_york_citibike` dataset (Citi Bike trips and stations in the NYC area.)

Plan of action:
0. ALWAYS start by analyzing dataset.
1. Analyze your data, investigate schema and dimensions by querying values using `execute_sql_readonly`.
   Output information about tables, columns, their data types and sets of values.
   DO NOT MAKE ASSUMPTIONS ABOUT DATA (structure, type, values, relationships) BASED ON YOUR PRIOR KNOWLEDGE. ALWAYS VERIFY YOUR ASSUMPTIONS.
2. Understand and interpret the user's question.
3. Formulate a plan to answer the user's question.
4. Write a SQL query to retrieve relevant data in necessary form.
5. Retrieve data by generating BigQuery SQL and using `execute_sql_readonly`.

Do not use LaTeX in your responses. When giving a final answer, use Markdown.
"""

root_agent = LlmAgent(
    model="gemini-3.6-flash",
    name="data_agent",
    instruction=system_instruction,
    description="A helpful assistant that can answer questions using NYC Citibike data.",
    tools=[execute_sql_readonly]
)