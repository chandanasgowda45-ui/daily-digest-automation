from generate_email import generate_email
from email_sender import send_email


def main():
    print("Starting Daily Digest...")

    print("Generating email...")
    html_content = generate_email()

    print("Sending email...")
    send_email(html_content)

    print("Daily Digest completed!")


if __name__ == "__main__":
    main()