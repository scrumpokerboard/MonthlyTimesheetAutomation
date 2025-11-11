import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

def send_email(sender_email, app_password, recipient_email, subject, body):
    msg = MIMEMultipart("alternative")
    msg["From"] = sender_email
    msg["To"] = recipient_email
    msg["Subject"] = subject

    # Plain text version
    msg.attach(MIMEText(body, "plain"))

    # HTML version with proper table formatting
    html_body = body.replace("\n", "<br>")
    # Convert markdown table to HTML table
    if "|" in html_body:
        lines = body.split("\n")
        html_parts = []
        in_table = False

        for i, line in enumerate(lines):
            if "|" in line and "---" not in line:
                if not in_table:
                    html_parts.append('<table border="1" cellpadding="8" cellspacing="0" style="border-collapse: collapse; font-family: Arial, sans-serif; font-size: 14px;">')
                    in_table = True

                cells = [cell.strip() for cell in line.split("|")[1:-1]]

                # Check if it's a header row (first table row)
                if i > 0 and lines[i-1].count("|") == 0:
                    html_parts.append("<thead><tr style='background-color: #4CAF50; color: white;'>")
                    for cell in cells:
                        html_parts.append(f"<th style='padding: 10px; text-align: left;'>{cell}</th>")
                    html_parts.append("</tr></thead><tbody>")
                elif "---" not in line:
                    html_parts.append("<tr style='background-color: #f2f2f2;'>")
                    for cell in cells:
                        html_parts.append(f"<td style='padding: 10px;'>{cell}</td>")
                    html_parts.append("</tr>")
            elif "---" in line and "|" in line:
                # Skip separator line
                continue
            else:
                if in_table:
                    html_parts.append("</tbody></table>")
                    in_table = False
                html_parts.append(line + "<br>")

        if in_table:
            html_parts.append("</tbody></table>")

        html_body = "".join(html_parts)

    msg.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, app_password)
        smtp.send_message(msg)
    print(f"Email sent to {recipient_email}")