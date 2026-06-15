from gmail_reader import fetch_recent_emails
from classifier import classify_email


def run_email_agent():
    emails = fetch_recent_emails(10)

    print("\nSmart Inbox Digest\n")

    for email in emails:
        result = classify_email(email)

        print("Subject:", email["subject"])
        print("From:", email["from"])
        print("Category:", result["category"])
        print("Priority:", result["priority"])
        print("Confidence:", result["confidence"])
        print("Reason:", result["reason"])
        print("Suggested Action:", result["suggested_action"])
        print("-" * 100)


if __name__ == "__main__":
    run_email_agent()
