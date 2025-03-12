import re
email_log = """ Email received June 2 from user1@email.com,
                            Email received June 2 from user2@email.com.
                            Email rejected June 2 from invalid_email@email.com"""
print(re.findall("\w+@\w+\.\w+", email_log))


def funkcja():
    """
   Jeśli zastanawiasz się co robi ta funkcja
   .
   .
   .
   .
   To nie jesteś sam :)
   Ale może kiedyś się dowiemy
    """
    pass
print(funkcja.__doc__)

"""
Te linie są zignorowane przez interpreter Pythona,
ponieważ nie są powiązane z żadnym kodem.
"""
print("""Witaj, świecie!
---
---
""")


import re
pattern = "\w+:\s\d+"
employee_logins_string = "1001 bmoreno: 12 Marketing 1002 tshah: 7 Human Resources 1003 sgilmore: 5 Finance"
print(re.findall(pattern, employee_logins_string))