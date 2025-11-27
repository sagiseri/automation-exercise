import random
import string

def random_email():
    prefix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    return f"{prefix}@test.com"

def random_name():
    return ''.join(random.choices(string.ascii_letters, k=6))

def random_password(length=8):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))
