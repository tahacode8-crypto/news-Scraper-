import smtplib
from datetime import datetime
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

from config import (
    GMAIL_ADDRESS,
    GMAIL_APP_PASSWORD,
    EMAIL_TO,
)


def send_email_digest(html_blocks: list[str]) -> None:
    """
    Send an HTML email containing all generated news articles.
    """

    news_html = "".join(
        f"""
        <div class="news-item">
            {block}
        </div>
        """
        for block in html_blocks
    )

    body = f"""
<!DOCTYPE html>
<html>

<body style="
    margin:0;
    padding:0;
    background:#f7fafc;
    font-family:Arial,sans-serif;
">

<div style="
    max-width:700px;
    margin:30px auto;
    background:#ffffff;
    border-radius:12px;
    border:1px solid #e2e8f0;
    overflow:hidden;
">

<div style="
    background:#f0fff4;
    padding:25px;
    text-align:center;
    border-bottom:2px solid #e94560;
">

<h1 style="
    margin:0;
    font-size:24px;
">
📰 AI News Digest
</h1>

<p style="margin-top:10px;">
{datetime.now().strftime('%B %d, %Y')}
</p>

</div>

<div style="padding:30px;">

{news_html}

</div>

<div style="
    text-align:center;
    padding:18px;
    border-top:1px solid #e2e8f0;
    font-size:12px;
    color:#888;
">

Generated automatically using your Python News Aggregator

</div>

</div>

</body>

</html>
"""

    message = MIMEMultipart("alternative")

    message["Subject"] = "AI News Digest"

    message["From"] = GMAIL_ADDRESS

    message["To"] = EMAIL_TO

    message.attach(
        MIMEText(body, "html")
    )

    with smtplib.SMTP_SSL(
        "smtp.gmail.com",
        465,
    ) as server:

        server.login(
            GMAIL_ADDRESS,
            GMAIL_APP_PASSWORD,
        )

        server.sendmail(
            GMAIL_ADDRESS,
            EMAIL_TO,
            message.as_string(),
        )

    print("✅ Email sent successfully.")