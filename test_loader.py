# TESTING FOR ANSWER_KEY.PY
# import os
# from loader import load_email
# from scoring import score_email
# from answer_key import ANSWER_KEY

# correct = 0

# for name in sorted(os.listdir("samples")):
#    if name.endswith(".eml"):
#        result = score_email(load_email("samples/" + name))
#        expected = ANSWER_KEY[name]
#        if result["level"] == expected:
#            print("OK      ", name, expected, result["score"])
#            correct += 1
#        else:
#            print("Mismatch", name, "expected", expected, "got", result["level"], result["score"])
            
#print(correct, "of", len(ANSWER_KEY), "correct")


# TESTING FOR SCORING.PY
# from loader import load_email
# from scoring import score_email
# print(score_email(load_email("samples/phish_spoofed_sender.eml")))


# TESTING FOR CHECK ATTACHMENTS
# from loader import load_email
# from checks import check_attachments
# data = load_email("samples/phish_failed_auth.eml")
# print(check_attachments(data))


# TESTING FOR CHECK LINKS
# import os
# from loader import load_email
# from checks import check_links
# for name in sorted(os.listdir("samples")):
#    if name.endswith(".eml"):
#        data = load_email("samples/" + name)
#        print(name, check_links(data))


# TESTING FOR IS IP
# from checks import is_ip
# print(is_ip("203.0.113.5"))
# print(is_ip("fashionistatime.test"))
# print(is_ip("192.0.2.10"))
# print(is_ip(None))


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


# TESTING FOR GET DOMAIN - EDGE CASES
# from loader import load_email
# from checks import get_domain
# data = load_email("samples/phish_all_pass.eml")
# print(get_domain(data["from"]))
# print(get_domain(data["reply_to"]))
# print(get_domain(data["return_path"]))


# TESTING FOR GET DOMAIN - RANDOM TEST
# from checks import get_domain
# print(get_domain('Account Security <security@paypa1-help.test>'))
# print(get_domain('<bounce@mail.trailwind-outfitters.test>'))
# print(get_domain(''))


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