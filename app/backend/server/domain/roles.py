"""The five login roles, the five station roles (data only) and the role matrix of domain.md (D-66, D-67, D-68).
Role checks raise 403 FORBIDDEN_ROLE; the hall scope is part of the same matrix."""
from ..errors import conflict, forbidden

ELECTRONICS = 1

# Picker order. `hall_id` scopes hall_responsible to Electronics (hall 1).
ROLE_DEFS = [
    {"id": "santa", "label": "Santa", "can": "Superadmin: sees everything", "hall_id": None},
    {"id": "halls_administrator", "label": "Halls administrator",
     "can": "Sees halls and cards; selects elves for positions and removes them", "hall_id": None},
    {"id": "hall_responsible", "label": "Electronics hall responsible",
     "can": "Sees only the Electronics hall; fills its positions and keeps its station guides",
     "hall_id": ELECTRONICS},
    {"id": "electronics_technician", "label": "Electronics technician",
     "can": "Changes boards and files board requests: sees only requests", "hall_id": None},
    {"id": "seasonal_elf", "label": "Seasonal elf", "can": "Fills in the questionnaire before the season",
     "hall_id": None},
]

# The roles that answer for stations: station data, never a login (R1-17, R1-38).
STATION_ROLE_DEFS = [
    {"id": "setup_technician", "label": "Setup technician"},
    {"id": "shift_lead", "label": "Shift lead"},
    {"id": "quality_technician", "label": "Quality technician"},
    {"id": "repair_technician", "label": "Repair technician"},
    {"id": "intake_technician", "label": "Intake technician"},
]
STATION_ROLES = tuple(r["id"] for r in STATION_ROLE_DEFS)

NOT_ASSIGNED = "No responsible is assigned to this station, so its cards cannot be updated."

LANDING = {"hall_responsible": "/halls/1", "electronics_technician": "/requests", "seasonal_elf": "/questionnaire"}

ADMINS = ("santa", "halls_administrator")
READERS = ADMINS + ("hall_responsible",)  # open hall, station, cards, notes, guides (read)


def landing_for(role_id: str) -> str:
    return LANDING.get(role_id, "/halls")


class Policy:
    """Role-level checks; each raises 403 FORBIDDEN_ROLE unless stated."""

    def __init__(self, role):
        self.role = role

    def _allow(self, ok: bool) -> None:
        if not ok:
            raise forbidden()

    # booleans
    def is_reader(self) -> bool:
        return self.role.id in READERS

    def can_see_hall(self, hall_id: int) -> bool:
        if self.role.id in ADMINS:
            return True
        return self.role.id == "hall_responsible" and self.role.hall_id == hall_id

    def sees_waiting(self) -> bool:
        return self.role.id in ADMINS

    def sees_requests(self) -> bool:
        return self.role.id in ("santa", "electronics_technician")

    def sees_report(self) -> bool:
        return self.role.id == "santa"

    def can_act_at(self, station) -> bool:
        """Save a revision and confirm paper here (D-67, D-80): a reader of the hall, station has a role."""
        return (self.is_reader() and self.can_see_hall(station.hall_id)
                and station.responsible_role_id is not None)

    def may_read_notes(self, station) -> bool:
        return self.is_reader() and self.can_see_hall(station.hall_id)

    # checks
    def require_reader(self) -> None:
        """The role-level check of every hall, station, card, notes and guide read (before the 404s)."""
        self._allow(self.is_reader())

    def require_halls_list(self) -> None:
        self._allow(self.role.id in ADMINS)

    def require_waiting(self) -> None:
        self._allow(self.sees_waiting())

    def require_requests(self) -> None:
        self._allow(self.sees_requests())

    def require_report(self) -> None:
        self._allow(self.sees_report())

    def require_hall(self, hall_id: int) -> None:
        self._allow(self.can_see_hall(hall_id))

    def require_station(self, station) -> None:
        self.require_reader()
        self.require_hall(station.hall_id)

    def require_station_actor(self, station) -> None:
        """D-67: role, hall scope, then 409 when the station has no responsible role."""
        self.require_station(station)
        if station.responsible_role_id is None:
            raise conflict("STATION_NOT_ASSIGNED", NOT_ASSIGNED)

    def require_note_reader(self, station) -> None:
        """D-68: the three readers with hall scope; nobody at a station with no role."""
        self.require_station(station)
        self._allow(station.responsible_role_id is not None)

    def require_placer(self, station) -> None:
        self.require_station(station)

    def require_remover(self) -> None:
        self._allow(self.role.id in ADMINS)

    def require_questionnaire(self) -> None:
        self._allow(self.role.id in ("seasonal_elf", "santa"))
