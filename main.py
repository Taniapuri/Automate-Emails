from email_services import send_email

def load_recipients(filename):
    recipients = []
    with open(filename, 'r', encoding='utf-8') as file:
        for line_number, line in enumerate(file, 1):
            line = line.strip()
            if not line or ',' not in line:
                print(f"⚠️ Skipping invalid line {line_number}: '{line}'")
                continue
            try:
                name, email = line.split(',', 1)
                recipients.append((name.strip(), email.strip()))
            except ValueError:
                print(f"❌ Could not parse line {line_number}: '{line}'")
    return recipients


def main():
    recipients = load_recipients('data.txt')

    subject = "Write customized subject here"

    common_message = "Write your customized msg here"

    for name, email, in recipients:
        personalized_message = f"Dear {name},\n\n{common_message}"
        send_email(recipient=email, name=name, subject=subject, message_body=personalized_message)

if __name__ == "__main__":
    main()

