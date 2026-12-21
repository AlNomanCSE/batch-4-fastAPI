from app.common.crud_base import CRUDBase
from app.registration.models import Registration


class RegisrationService(CRUDBase[Registration]):
    unique_fields = {
        "email": "This email is already registred!",
        "uname": "This username is already taken!",
    }


registration_service = RegisrationService(Registration)
