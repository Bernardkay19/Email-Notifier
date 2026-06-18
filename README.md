# Email Notifier System

A Python-based email monitoring system that integrates Gmail IMAP and Telegram Bot APIs to provide real-time notifications for important emails.

The application monitors incoming emails, filters messages based on specific senders and keywords, and instantly delivers alerts to Telegram.

## Features

- Real-time email monitoring
- Gmail IMAP integration
- Telegram notifications
- Sender and keyword filtering
- Ignores previously received emails
- Lightweight and easy to deploy

## Technologies

- Python
- Gmail IMAP
- Telegram Bot API
- Requests
- IMAPClient

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/email-notifier.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `config.py` file:

```python
BOT_TOKEN = "YOUR_BOT_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"

EMAIL = "your_email@gmail.com"
APP_PASSWORD = "your_gmail_app_password"
```

Run:

```bash
python main.py
```
