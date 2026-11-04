"""Test configuration: target site and test accounts (public demo data of saucedemo)."""
import os

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
STANDARD_USER = "standard_user"
LOCKED_OUT_USER = "locked_out_user"
PASSWORD = "secret_sauce"
HEADLESS = os.getenv("HEADLESS", "1") == "1"
TIMEOUT = 10
