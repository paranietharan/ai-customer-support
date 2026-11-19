"""Preview an acknowledgement for a synthetic or live inbox message."""
import argparse
import json
from pathlib import Path



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Read one message from Gmail")
    parser.add_argument("--send", action="store_true", help="Send the displayed acknowledgement in live mode")
    args = parser.parse_args()
    if args.send and not args.live:
        parser.error("--send requires --live")

    if args.live:
        from app.gmail import Gmail

        gmail = Gmail(prepare_labels=False)
        ids = gmail.list_new_message_ids(max_results=1)
        if not ids:
            print("No new messages.")
            return
        message = gmail.get_message(ids[0])
    else:
        fixture = Path(__file__).with_name("sample_message.json")
        message = json.loads(fixture.read_text())

    reply = "Thanks, we received your email."
    headers = {h["name"].lower(): h["value"] for h in message["payload"]["headers"]}
    print("Subject:", headers.get("subject", "(no subject)"))
    print("Proposed reply:", reply)
    if args.send:
        gmail.send_reply(message, reply)
        print("Reply sent.")


if __name__ == "__main__":
    main()
