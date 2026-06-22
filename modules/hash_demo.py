
import hashlib

def create_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()
