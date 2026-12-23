from loader import load_email
from checks import check_authentication
data = load_email("samples/phish_soft_fail.eml")
print(check_authentication(data))

# data = load_email("samples/phish_risky_attach.eml")
# print(data["body"])
# print(data["attachments"])

# from checks import get_result
# text = "mx.google.com; spf=fail smtp.mailfrom=bounce@mailer-example.test; dkim=none; dmarc=fail"

# print(get_result(text, "spf"))
# print(get_result(text, "dkim"))
# print(get_result(text, "dmarc"))
# print(get_result(text, "arc"))