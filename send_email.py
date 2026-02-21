import smtplib, ssl

def send_email(message):
    host = "smtp.gmail.com"
    port = 465

    username = "anmoltopno791@gmail.com"
    password = "XtenAnmol012"

    receiver = "app8flask@gmail.com"
    context = ssl.create_default_context()

    with smtplib.SMTP_SSL(host, port, context=context) as server:
        server.login(username, password)
        server.sendmail(username, receiver, "Hello, here are the latest news articles:\n\n" + message.decode("utf-8"))