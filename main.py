import time
import email
import requests
from imapclient import IMAPClient
from config import BOT_TOKEN, CHAT_ID, EMAIL, APP_PASSWORD

# Track the latest email UID
last_uid = 0


def send_telegram_message(text):
    """Send message to Telegram"""
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    try:
        requests.post(
            url,
            data={
                "chat_id": CHAT_ID,
                "text": text
            },
            timeout=10
        )
    except Exception as e:
        print(f"Telegram Error: {e}")


def initialize_latest_uid():
    """Get the newest email UID when the bot starts"""
    global last_uid

    try:
        with IMAPClient("imap.gmail.com", ssl=True) as server:
            server.login(EMAIL, APP_PASSWORD)
            server.select_folder("INBOX")

            messages = server.search(["ALL"])

            if messages:
                last_uid = max(messages)

        print(f"Starting monitoring from UID: {last_uid}")

    except Exception as e:
        print(f"Initialization Error: {e}")


def check_emails():
    global last_uid

    try:
        with IMAPClient("imap.gmail.com", ssl=True) as server:

            server.login(EMAIL, APP_PASSWORD)
            server.select_folder("INBOX")

            all_uids = server.search(['ALL'])

            new_uids = [
                uid for uid in all_uids
                if uid > last_uid
            ]

            if not new_uids:
                return

            print(f"Found {len(new_uids)} new email(s)")

            for uid in sorted(new_uids):

                raw_message = server.fetch([uid], ['RFC822'])

                bytes_data = raw_message[uid][b'RFC822']

                msg = email.message_from_bytes(bytes_data)

                from_header = msg.get("From", "")
                subject = msg.get("Subject", "")

                print("\nNew Email")
                print(f"UID: {uid}")
                print(f"From: {from_header}")
                print(f"Subject: {subject}")

                sender_text = from_header.lower()
                subject_text = subject.lower()

                if (
                    "amalitech" in sender_text
                    or "amalitech" in subject_text
                    or "prince" in sender_text
                    or "davies" in sender_text
                ):

                    alert_text = (
                        "📧 AMALITECH ALERT\n\n"
                        f"From: {from_header}\n"
                        f"Subject: {subject}"
                    )

                    send_telegram_message(alert_text)

                last_uid = uid

    except Exception as e:
        print(f"Email Check Error: {e}")

# -------------------------
# STARTUP
# -------------------------

initialize_latest_uid()

send_telegram_message(
    "🤖 Amalitech Email Tracker is running and waiting for NEW emails."
)

print("Monitoring started...")

while True:
    check_emails()
    time.sleep(15)