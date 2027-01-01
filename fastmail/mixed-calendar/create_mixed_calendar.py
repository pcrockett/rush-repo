# /// script
# requires-python = ">=3.11"
# dependencies = ["caldav"]
# ///

import getpass
import os

from caldav import get_davclient

account = os.environ["FASTMAIL_ACCOUNT"]
collection_name = os.environ["FASTMAIL_COLLECTION_NAME"]
password = os.environ.get("FASTMAIL_APP_PASSWORD")
if not password:
    password = getpass.getpass("Fastmail app password: ")

with get_davclient(
    url="https://caldav.fastmail.com/dav/calendars",
    username=account,
    password=password,
) as client:
    principal = client.get_principal()
    calendar = principal.make_calendar(
        name=collection_name,
        supported_calendar_component_set=["VEVENT", "VTODO"],
    )
    print("Calendar URL:", calendar.url)
    print("Supported components:", calendar.get_supported_components())
