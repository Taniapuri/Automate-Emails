# Automate Emails

Automate Emails is a Python project that allows you to send personalized emails to multiple recipients using a simple data file. It leverages environment variables for secure credential management and supports customizable email content.

## Features

- Send bulk emails with personalized greetings.
- Securely manage email credentials using a `.env` file.
- Skip and report invalid recipient data.
- Easy configuration and setup.

## Prerequisites

- Python 3.7 or higher
- An SMTP-enabled email account (e.g., Gmail, Outlook)
- Access to your SMTP server details

## Installation

1. **Clone the repository:**
   ```sh
   git clone https://github.com/yourusername/automate-emails.git
   cd automate-emails
   ```

2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

3. **Create a `.env` file in the project root:**
   ```
   Email_Address=your_email@example.com
   Password=your_email_password_or_app_password
   SMTP_SERVER=smtp.example.com
   SMTP_PORT=587
   ```

   > **Note:** For Gmail, use an [App Password](https://support.google.com/accounts/answer/185833) if 2FA is enabled.

4. **Prepare your `data.txt` file:**
   - Each line should contain: `Name,Email`
   - Example:
     ```
     Alice,alice@example.com
     Bob,bob@example.com
     ```

## Usage

1. **Customize your email:**
   - Edit `main.py` to set your desired subject and message.

2. **Run the script:**
   ```sh
   python main.py
   ```

3. **Check the output:**
   - Successful emails are confirmed in the terminal.
   - Invalid lines in `data.txt` are reported and skipped.

## File Structure

```
Automate Emails/
├── email_services.py   # Handles email sending
├── main.py             # Main script to load recipients and send emails
├── requirements.txt    # Python dependencies
├── .env                # Email credentials (not tracked by git)
├── .gitignore          # Ignores .env and data.txt
└── data.txt            # List of recipients
```

## Security

- **Never share your `.env` file or credentials.**
- `.env` and `data.txt` are ignored by git via `.gitignore`.

## Troubleshooting

- **Authentication errors:** Double-check your credentials and SMTP settings.
- **Gmail users:** Use an App Password if you have 2-Step Verification enabled.
- **Invalid lines in `data.txt`:** The script will skip and report them.

## License

This project is licensed under the MIT License.

---

**Contributions and feedback