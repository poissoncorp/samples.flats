from typing import Optional, List
from pydantic import BaseModel


class GeoPoint:
    """Represents a geographical point with latitude and longitude."""

    def __init__(self, latitude: float = None, longitude: float = None):
        self.latitude = latitude
        self.longitude = longitude

    @classmethod
    def from_json(cls, json_data: dict):
        return cls(json_data.get("latitude"), json_data.get("longitude"))

    def to_json(self):
        return {"latitude": self.latitude, "longitude": self.longitude}


class EVCharger:
    """EV Charger model for RavenDB with geospatial data."""

    def __init__(
        self,
        name: str = None,
        operator_name: str = None,
        address: str = None,
        location: GeoPoint = None,
        charger_types: Optional[List[str]] = None,
        power_kw: Optional[float] = None,
        num_ports: Optional[int] = None,
        available_24_7: Optional[bool] = None,
    ):
        self.name = name
        self.operator_name = operator_name
        self.address = address
        self.location = location
        self.charger_types = charger_types or []
        self.power_kw = power_kw
        self.num_ports = num_ports
        self.available_24_7 = available_24_7

    @classmethod
    def from_json(cls, json_data: dict):
        return cls(
            name=json_data.get("name"),
            operator_name=json_data.get("operator_name"),
            address=json_data.get("address"),
            location=GeoPoint.from_json(json_data.get("location", {})),
            charger_types=json_data.get("charger_types", []),
            power_kw=json_data.get("power_kw"),
            num_ports=json_data.get("num_ports"),
            available_24_7=json_data.get("available_24_7"),
        )

    def to_json(self) -> dict:
        return {
            "name": self.name,
            "operator_name": self.operator_name,
            "address": self.address,
            "location": self.location.to_json(),
            "charger_types": self.charger_types,
            "power_kw": self.power_kw,
            "num_ports": self.num_ports,
            "available_24_7": self.available_24_7,
        }


class EVChargerResponse(BaseModel):
    """Response model for EV charger API."""

    name: str
    operator_name: str
    address: str
    latitude: float
    longitude: float
    charger_types: Optional[List[str]] = None
    power_kw: Optional[float] = None
    num_ports: Optional[int] = None
    available_24_7: Optional[bool] = None
    distance: Optional[float] = None  # Distance in kilometers
    google_maps_link: Optional[str] = None  # Google Maps link


class SearchByRadiusRequest(BaseModel):
    """Request model for radius-based search."""

    latitude: float
    longitude: float
    radius_km: float
