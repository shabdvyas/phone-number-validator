"""Phone Number Validator — check international phone numbers (E.164 style).

Validates the general shape of a phone number: optional leading +,
country code, sensible digit count, and no invalid characters.
It checks format only — it cannot tell whether a number is in service.
"""

import re
import sys

# A small table of common country codes and their expected lengths.
COUNTRY_CODES = {
    "1": ("USA / Canada", 10), "44": ("United Kingdom", 10),
    "91": ("India", 10), "61": ("Australia", 9), "81": ("Japan", 10),
    "49": ("Germany", 10), "33": ("France", 9), "86": ("China", 11),
    "7": ("Russia", 10), "55": ("Brazil", 11), "971": ("UAE", 9),
    "92": ("Pakistan", 10), "880": ("Bangladesh", 10),
}


def validate(number: str) -> dict:
    raw = number.strip()
    if not raw:
        return {"valid": False, "reason": "Empty input."}
    if not re.match(r"^\+?[\d][\d\s\-().]*$", raw):
        return {"valid": False, "reason": "Contains invalid characters (digits, +, spaces, -, ( ) only)."}
    digits = re.sub(r"\D", "", raw)
    if not raw.startswith("+"):
        return {"valid": False, "reason": "Missing country code — start with + and the country code (e.g. +91)."}
    if not 8 <= len(digits) <= 15:
        return {"valid": False, "reason": f"Total digit count {len(digits)} is out of range (8-15)."}
    for code in sorted(COUNTRY_CODES, key=len, reverse=True):
        if digits.startswith(code):
            name, national_len = COUNTRY_CODES[code]
            national = digits[len(code):]
            if len(national) == national_len:
                return {"valid": True, "country": name,
                        "reason": f"Valid format for {name}."}
            return {"valid": False, "country": name,
                    "reason": f"{name} numbers need {national_len} digits after +{code}, got {len(national)}."}
    return {"valid": True, "country": "Unknown country code",
            "reason": "Valid general format (country code not in the known list)."}


def main() -> None:
    values = sys.argv[1:]
    if not values:
        print("Phone Number Validator — enter a number like +91 98765 43210 (or 'q' to quit).")
        try:
            entry = input("Phone: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return
        if entry.lower() in ("q", "quit", "exit"):
            return
        values = [entry]
    for value in values:
        result = validate(value)
        status = "VALID" if result["valid"] else "INVALID"
        country = result.get("country", "")
        print(f"{value} -> {status} | {country} | {result['reason']}")


if __name__ == "__main__":
    main()
