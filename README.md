# Phone Number Validator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Validate international phone numbers in E.164 format, checking country code and digit length.

## Features

- Validates international phone numbers in E.164 style
- Checks for a leading + and country code
- Verifies digit count for common countries (India, USA, UK, and more)
- Clear error messages for missing country code or wrong length

## How to Run

```bash
python3 phone_number_validator.py
```

Or pass a value directly as an argument, for example:

```bash
python3 phone_number_validator.py "+91 98765 43210"
```

No extra packages are needed — Python's standard library only.

## Example Output

```
$ python3 phone_number_validator.py "+91 98765 43210"
+91 98765 43210 -> VALID | India | Valid format for India.

$ python3 phone_number_validator.py 9876543210
9876543210 -> INVALID |  | Missing country code — start with + and the country code (e.g. +91).
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
