import hmac
import hashlib

key = b"secretkey"
message = b"Hello World"

hash1 = hmac.new(key, message, hashlib.sha256).hexdigest()

hash2 = hmac.new(key, message, hashlib.sha256).hexdigest()

if hmac.compare_digest(hash1, hash2):
    print("Message is authentic")
else:
    print("Message is modified")
