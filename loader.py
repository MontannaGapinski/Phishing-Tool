from email import policy
from email.parser import BytesParser

def load_email(path):
    with open(path, "rb") as f:
        msg = BytesParser(policy=policy.default).parse(f)
    body_part = msg.get_body(preferencelist=("plain", "html"))
 
    attachment_names = []
    for part in msg.iter_attachments():
        attachment_names.append(part.get_filename() or "")

    dictionary = {
        "from" : msg["From"] or "",
        "reply_to" : msg["Reply-To"] or "",
        "return_path" : msg["Return-Path"] or "",
        "subject" : msg["Subject"] or "",
        "authentication_results" : msg["Authentication-Results"] or "",
        "body" : body_part.get_content() if body_part is not None else "",
        "attachments" : attachment_names,
        "filename" : path
    }
    return dictionary