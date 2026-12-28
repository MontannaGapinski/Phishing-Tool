import os, sys
from loader import load_email
from scoring import score_email
from checks import check_authentication, check_sender_mismatch, check_language, check_links, check_attachments


if len(sys.argv) < 2:
    sys.exit("Usage: python3 phishing_tool.py <folder>")

path = sys.argv[1]
if not os.path.isdir(path):
    sys.exit("Folder not found: " + path)

results = []

for name in sorted(os.listdir(path)):
    if name.endswith(".eml"):
        result = score_email(load_email(os.path.join(path,name)))
        results.append(result)

if not results:
    sys.exit("No .eml files found in " + path)


# printing report section
def print_results(results):
    ranked = sorted(results, key=lambda r: r["score"], reverse=True)

    for result in ranked:
        print(f"{os.path.basename(result['filename'])} [{result['level']}, score {result['score']}]")
        for reason in result["reasons"]:
            print(" - " + reason)
        print()


# printing summary section
def print_summary(results):
    counts = {
        "High" : 0,
        "Medium" : 0,
        "Low" : 0
    }

    for result in results:
        counts[result['level']] += 1

    print(f"High: {counts['High']}")
    print(f"Medium: {counts['Medium']}")
    print(f"Low: {counts['Low']}")
    print()
    
    fired = {}
    for result in results:
        for name, points in result["breakdown"].items():
            if points > 0:
                fired[name] = fired.get(name,0) + 1

    print("Checks that fired: ")       
    ranked = sorted(fired.items(), key=lambda item: item[1], reverse=True)

    for name, count in ranked:
        print(f"{name}: {count} of {len(results)} emails")



print_results(results)
print()
print("SUMMARY:")
print_summary(results)
print()