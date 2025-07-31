
from langchain.tools import Tool
from services.calculator import calc_summary

tools = [
    Tool.from_function(
        name="summarize_amounts",
        func=calc_summary,
        description="Berechnet Summen nach Kategorien oder Zeiträumen"
    )
]
