from Crypto.Hash import SHA256
from Crypto.PublicKey import RSA
from Crypto.Signature import pkcs1_15

print("🔐 Generating RSA key pair...")
key = RSA.generate(2048)
private_key = key
public_key = key.publickey()
print("✅ Keys generated successfully.\n")


message = b"Transfer Rs. 50,000 to Account No. 1234567890"
print("📩 Original Message:")
print(message.decode(), "\n")

print("🔁 Generating SHA-256 Hash...")
hash_object = SHA256.new(message)
message_hash = hash_object.digest()
print("✅ Message Hash (Digest):", hash_object.hexdigest(), "\n")

print("✍️ Creating Digital Signature...")
signature = pkcs1_15.new(private_key).sign(hash_object)
print("✅ Digital Signature Created Successfully.\n")

print("🏦 Verifying Signature at Receiver Side (Bank)...")
try:
    pkcs1_15.new(public_key).verify(SHA256.new(message), signature)
    print("✅ Transaction Verified: Digital Signature is VALID.\n")
except (ValueError, TypeError):
    print("❌ Verification Failed: Invalid Signature.\n")

tampered_message = b"Transfer Rs. 5,000 to Account No. 1234567890"
print("⚠️ Testing with Tampered Message:")
print(tampered_message.decode(), "\n")

try:
    pkcs1_15.new(public_key).verify(SHA256.new(tampered_message), signature)
    print("❌ Tampered Message Verified (Incorrect!) - Security Breach!\n")
except (ValueError, TypeError):
    print("🚫 Tampered Message Detected: Signature INVALID.\n")

print("===============================================")
print("🧾 RESULT SUMMARY:")
print("→ Original Message Verified Successfully ✅")
print("→ Tampered Message Rejected ❌")
print("===============================================")
