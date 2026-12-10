
import re

def redact_pii(text):
    """Remove common personal information from ticket text."""

    # Redact email addresses
    text = re.sub(
        r'[\w.+-]+@[\w-]+\.[\w.-]+',
        '[EMAIL REDACTED]',
        text
    )

    # Redact phone numbers
    text = re.sub(
        r'(?<!\w)\+?\d[\d\s().-]{7,}\d(?!\w)',
        '[PHONE REDACTED]',
        text
    )

    return text