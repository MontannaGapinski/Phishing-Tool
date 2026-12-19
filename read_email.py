import sys
from email import policy
from email.parser import BytesParser

path = sys.argv[1]

with open(path, "rb") as f:
    msg = BytesParser(policy=policy.default).parse(f)

print(msg["From"])
print(msg["Reply-To"])
print(msg["Subject"])
print(msg["Authentication-Results"])