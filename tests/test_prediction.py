
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.classifier import predict_ticket

ticket = """
My laptop is connected to Wi-Fi,
but I cannot access the internet.
"""

result = predict_ticket(ticket)

print("\n===== ML CLASSIFICATION RESULT =====")
print(result)
