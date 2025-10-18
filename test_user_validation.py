import unittest
from user_validation import UserValidation

class TestUserValidation(unittest.TestCase):

    # Email tests (10 cases)
    def test_valid_email_returns_true(self):
        email = "user@example.com"
        self.assertTrue(UserValidation.validate_email(email))

    def test_email_missing_at_symbol_returns_false(self):
        email = "userexample.com"
        self.assertFalse(UserValidation.validate_email(email))

    def test_email_missing_domain_returns_false(self):
        email = "user@"
        self.assertFalse(UserValidation.validate_email(email))

    def test_email_invalid_tld_returns_false(self):
        email = "user@mail.c"
        self.assertFalse(UserValidation.validate_email(email))

    def test_email_with_subdomain_returns_true(self):
        email = "user@mail.company.com"
        self.assertTrue(UserValidation.validate_email(email))

    def test_email_with_valid_special_characters_returns_true(self):
        email = "ramy.gomaa_21@mail.co"
        self.assertTrue(UserValidation.validate_email(email))

    def test_uppercase_email_returns_true(self):
        email = "USER@MAIL.COM"
        self.assertTrue(UserValidation.validate_email(email))

    def test_email_with_space_returns_false(self):
        email = "user name@mail.com"
        self.assertFalse(UserValidation.validate_email(email))

    def test_empty_email_returns_false(self):
        email = ""
        self.assertFalse(UserValidation.validate_email(email))

    def test_none_email_returns_false(self):
        email = None
        self.assertFalse(UserValidation.validate_email(email))

    # Username tests (8 cases)
    def test_valid_username_returns_true(self):
        username = "ramy_gomaa"
        self.assertTrue(UserValidation.validate_username(username))

    def test_username_too_short_returns_false(self):
        username = "ab"
        self.assertFalse(UserValidation.validate_username(username))

    def test_username_too_long_returns_false(self):
        username = "ramygomaaisaverylongusername"
        self.assertFalse(UserValidation.validate_username(username))

    def test_username_with_spaces_returns_false(self):
        username = "ramy gomaa"
        self.assertFalse(UserValidation.validate_username(username))

    def test_username_with_symbols_returns_false(self):
        username = "ramy@123"
        self.assertFalse(UserValidation.validate_username(username))

    def test_username_with_digits_returns_true(self):
        username = "ramy123"
        self.assertTrue(UserValidation.validate_username(username))

    def test_empty_username_returns_false(self):
        username = ""
        self.assertFalse(UserValidation.validate_username(username))

    def test_none_username_returns_false(self):
        username = None
        self.assertFalse(UserValidation.validate_username(username))

    # Phone number tests (12 cases)
    def test_valid_vodafone_number_returns_true(self):
        phone = "01012345678"
        self.assertTrue(UserValidation.validate_phone_number(phone))

    def test_valid_orange_number_returns_true(self):
        phone = "01234567890"
        self.assertTrue(UserValidation.validate_phone_number(phone))

    def test_valid_etisalat_number_returns_true(self):
        phone = "01198765432"
        self.assertTrue(UserValidation.validate_phone_number(phone))

    def test_valid_we_number_returns_true(self):
        phone = "01555555555"
        self.assertTrue(UserValidation.validate_phone_number(phone))

    def test_valid_vodafone_with_country_code_returns_true(self):
        phone = "201012345678"
        self.assertTrue(UserValidation.validate_phone_number(phone))

    def test_valid_orange_with_country_code_returns_true(self):
        phone = "201234567890"
        self.assertTrue(UserValidation.validate_phone_number(phone))

    def test_invalid_prefix_returns_false(self):
        phone = "01812345678"
        self.assertFalse(UserValidation.validate_phone_number(phone))

    def test_phone_too_short_returns_false(self):
        phone = "0101234567"
        self.assertFalse(UserValidation.validate_phone_number(phone))

    def test_phone_too_long_returns_false(self):
        phone = "010123456789"
        self.assertFalse(UserValidation.validate_phone_number(phone))

    def test_phone_contains_characters_returns_false(self):
        phone = "01012abc678"
        self.assertFalse(UserValidation.validate_phone_number(phone))

    def test_empty_phone_returns_false(self):
        phone = ""
        self.assertFalse(UserValidation.validate_phone_number(phone))

    def test_none_phone_returns_false(self):
        phone = None
        self.assertFalse(UserValidation.validate_phone_number(phone))

    # National ID tests (10 cases)
    def test_valid_national_id_returns_true(self):
        nid = "29812251234567"
        self.assertTrue(UserValidation.validate_national_id(nid))

    def test_national_id_too_short_returns_false(self):
        nid = "2981225123456"
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_national_id_too_long_returns_false(self):
        nid = "298122512345678"
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_national_id_contains_letters_returns_false(self):
        nid = "2981225AB34567"
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_national_id_invalid_century_code_returns_false(self):
        nid = "19812251234567"
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_national_id_invalid_month_returns_false(self):
        nid = "29813251234567"
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_national_id_invalid_day_returns_false(self):
        nid = "29812323234567"
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_national_id_invalid_governorate_code_returns_false(self):
        nid = "29812380034567"
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_empty_national_id_returns_false(self):
        nid = ""
        self.assertFalse(UserValidation.validate_national_id(nid))

    def test_none_national_id_returns_false(self):
        nid = None
        self.assertFalse(UserValidation.validate_national_id(nid))


if __name__ == '__main__':
    unittest.main()