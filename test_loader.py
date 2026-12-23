# TESTING FOR CHECK LANGUAGE
# from loader import load_email
# from checks import check_language
# data = load_email("samples/phish_soft_fail.eml")
# print(check_language(data))

# TESTING FOR CHECK SENDER MISMATCH
# from loader import load_email
# from checks import check_sender_mismatch
# data = load_email("samples/phish_all_pass.eml")
# print(check_sender_mismatch(data))

# TESTING FOR GET DOMAIN
# from loader import load_email
# from checks import get_domain
# data = load_email("samples/phish_all_pass.eml")
# print(get_domain(data["from"]))
# print(get_domain(data["reply_to"]))
# print(get_domain(data["return_path"]))

# TESTING FOR CHECK AUTHENTICATION
# from loader import load_email
# from checks import check_authentication
# data = load_email("samples/phish_soft_fail.eml")
# print(check_authentication(data))

# TESTING FOR LOAD EMAIL
# data = load_email("samples/phish_risky_attach.eml")
# print(data["body"])
# print(data["attachments"])

# TESTING FOR GET RESULT
# from checks import get_result
# text = "mx.google.com; spf=fail smtp.mailfrom=bounce@mailer-example.test; dkim=none; dmarc=fail"
# print(get_result(text, "spf"))
# print(get_result(text, "dkim"))
# print(get_result(text, "dmarc"))
# print(get_result(text, "arc"))