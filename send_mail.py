import os, smtplib, sys, json
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
import dns.resolver

to = os.environ['TO']; from_name = os.environ.get('FROM_NAME','GitHub'); from_addr = os.environ['FROM_ADDR']
subject = os.environ['SUBJECT']; body = os.environ['BODY']; html = os.environ.get('HTML','')
domain = to.split('@')[1]
mx = str(sorted(dns.resolver.resolve(domain, 'MX')[0].exchange).rstrip('.'))
msg = EmailMessage()
msg['From'] = f'{from_name} <{from_addr}>'
msg['To'] = to
msg['Subject'] = subject
msg['Date'] = formatdate(localtime=True)
msg['Message-ID'] = make_msgid(domain='github.com')
msg.set_content(body)
if html:
    msg.add_alternative(html, subtype='html')
with smtplib.SMTP(mx, 25, timeout=30) as s:
    s.ehlo()
    s.send_message(msg, from_addr=from_addr, to_addrs=[to])
print('sent to', to, 'via', mx)
