import re

ALLOWED_FIELDS = [
    "name",
    "mimeType",
    "fullText",
    "modifiedTime"
]

ALLOWED_OPERATORS = [
    "contains",
    "=",
    ">",
    "<",
    ">=",
    "<="
]


def validate_query(query: str):
    errors = []

    # Empty query
    if not query.strip():
        errors.append("Query is empty")

    # Basic quote balance check
    if query.count("'") % 2 != 0:
        errors.append("Unbalanced quotes")

    # Detect forbidden keywords
    forbidden = ["DELETE", "DROP", ";", "--", "-1", "+1", "month", "week", "day", "ago"]

    for token in forbidden:
        if token in query.lower():
            errors.append(f"Forbidden token detected: {token}. Use absolute dates instead.")

    # Validate allowed fields
    field_matches = re.findall(
        r"(name|mimeType|fullText|modifiedTime)",
        query
    )

    for field in field_matches:
        if field not in ALLOWED_FIELDS:
            errors.append(f"Invalid field: {field}")

    # Check for invalid date patterns
    if "modifiedTime" in query:
        # Should not contain relative date expressions
        if any(pattern in query.lower() for pattern in ["-1", "+1", "month", "week", "day ago"]):
            errors.append("Invalid date format. Use absolute ISO 8601 dates.")

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }