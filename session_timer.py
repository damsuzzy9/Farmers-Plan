from datetime import datetime
from zoneinfo import ZoneInfo
lagos_time = datetime.now(
    ZoneInfo ('Africa/Lagos')
)
print(lagos_time)