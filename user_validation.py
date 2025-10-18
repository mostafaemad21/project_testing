import re
from datetime import datetime

class UserValidation:
    @staticmethod
    def validate_email(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        # Basic RFC-like validation with allowance for subdomains and common chars
        pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        if re.match(pattern, email) is None:
            return False
        # Reject spaces anywhere
        if " " in email:
            return False
        return True

    @staticmethod
    def validate_username(username: str) -> bool:
        if not username or not isinstance(username, str):
            return False
        # 3-20 chars, letters, digits, underscore only
        pattern = r'^[A-Za-z0-9_]{3,20}$'
        return re.match(pattern, username) is not None

    @staticmethod
    def validate_phone_number(phone: str) -> bool:
        if not phone or not isinstance(phone, str):
            return False
        # Only digits allowed
        if not phone.isdigit():
            return False
        # Accept either 11 digits starting with 010/011/012/015
        valid_prefixes = ("010", "011", "012", "015")
        if len(phone) == 11 and phone.startswith(valid_prefixes):
            return True
        # Or 12 digits starting with '20' + one of the prefixes
        if len(phone) == 12 and phone.startswith("20") and phone[2:5] in valid_prefixes:
            return True
        return False

    @staticmethod
    def validate_national_id(national_id: str) -> bool:
        if not national_id or not isinstance(national_id, str):
            return False
        if not national_id.isdigit():
            return False
        if len(national_id) != 14:
            return False
        # Structure: C YY MM DD G G ... (C=century digit 2 or 3; G=governorate two digits)
        # Example: 29812251234567
        century = national_id[0]
        if century not in ("2", "3"):
            return False
        try:
            year = int(national_id[1:3])
            month = int(national_id[3:5])
            day = int(national_id[5:7])
            # Validate month/day by trying to construct a date.
            # Determine full year from century digit: 2 -> 1900s? In Egyptian IDs:
            # Historically: 2 => 1900s (i.e., 1900-1999), 3 => 2000s (2000-2099).
            full_year = (1900 if century == "2" else 2000) + year
            datetime(full_year, month, day)  # will raise ValueError if invalid
        except ValueError:
            return False
        # Governorate code: next two digits must be between 01 and 88 inclusive
        gov_code = int(national_id[7:9])
        if not (1 <= gov_code <= 88):
            return False
        return True