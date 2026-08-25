from pydantic import BaseModel


class   NotificationPreference(BaseModel):
    enabled: bool
