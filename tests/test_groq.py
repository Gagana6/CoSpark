
import sys
from pathlib import Path

# Add the project root to Python's search path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.llm import generate_recommendation

ticket = """
My laptop is connected to Wi-Fi,
but I cannot access the internet.
"""

result = generate_recommendation(
    ticket_text=ticket,
    ticket_type="Technical Issue",
    priority="High"
)

print("\n===== GROQ AI RESPONSE =====")
print(result)