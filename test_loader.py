from loader import load_email

data = load_email("samples/phish_risky_attach.eml")
print(data["body"])
print(data["attachments"])