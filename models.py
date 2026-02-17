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


class Flat:
    """Flat/Apartment model for RavenDB with geospatial data."""

    def __init__(
        self,
        title: str = None,
        address: str = None,
        location: GeoPoint = None,
        price_per_month: Optional[float] = None,
        bedrooms: Optional[int] = None,
        bathrooms: Optional[int] = None,
        area_sqm: Optional[float] = None,
        furnished: Optional[bool] = None,
        available_from: Optional[str] = None,
        description: Optional[str] = None,
    ):
        self.title = title
        self.address = address
        self.location = location
        self.price_per_month = price_per_month
        self.bedrooms = bedrooms
        self.bathrooms = bathrooms
        self.area_sqm = area_sqm
        self.furnished = furnished
        self.available_from = available_from
        self.description = description

    @classmethod
    def from_json(cls, json_data: dict):
        return cls(
            title=json_data.get("title"),
            address=json_data.get("address"),
            location=GeoPoint.from_json(json_data.get("location", {})),
            price_per_month=json_data.get("price_per_month"),
            bedrooms=json_data.get("bedrooms"),
            bathrooms=json_data.get("bathrooms"),
            area_sqm=json_data.get("area_sqm"),
            furnished=json_data.get("furnished"),
            available_from=json_data.get("available_from"),
            description=json_data.get("description"),
        )

    def to_json(self) -> dict:
        return {
            "title": self.title,
            "address": self.address,
            "location": self.location.to_json(),
            "price_per_month": self.price_per_month,
            "bedrooms": self.bedrooms,
            "bathrooms": self.bathrooms,
            "area_sqm": self.area_sqm,
            "furnished": self.furnished,
            "available_from": self.available_from,
            "description": self.description,
        }


class FlatResponse(BaseModel):
    """Response model for flat API."""

    title: str
    address: str
    latitude: float
    longitude: float
    price_per_month: Optional[float] = None
    bedrooms: Optional[int] = None
    bathrooms: Optional[int] = None
    area_sqm: Optional[float] = None
    furnished: Optional[bool] = None
    available_from: Optional[str] = None
    description: Optional[str] = None
    distance: Optional[float] = None  # Distance in kilometers
    google_maps_link: Optional[str] = None  # Google Maps link


class SearchByRadiusRequest(BaseModel):
    """Request model for radius-based search."""

    latitude: float
    longitude: float
    radius_km: float
    sort_by: Optional[str] = "distance"  # "distance" or "price"


class SearchByPolygonRequest(BaseModel):
    """Request model for polygon-based search."""

    wkt: str  # Well-Known Text format polygon, e.g., "POLYGON((2.3 48.8, 2.4 48.8, 2.4 48.9, 2.3 48.9, 2.3 48.8))"
    sort_by: Optional[str] = "distance"  # "distance" or "price"
    center_latitude: Optional[float] = None  # For distance calculation
    center_longitude: Optional[float] = None  # For distance calculation


class District:
    """District/Arrondissement model with polygon boundary for RavenDB."""

    def __init__(
        self,
        name: str = None,
        arrondissement_number: Optional[int] = None,
        boundary_wkt: str = None,  # WKT polygon defining district boundary
        description: Optional[str] = None,
        population: Optional[int] = None,
    ):
        self.name = name
        self.arrondissement_number = arrondissement_number
        self.boundary_wkt = boundary_wkt
        self.description = description
        self.population = population

    @classmethod
    def from_json(cls, json_data: dict):
        return cls(
            name=json_data.get("name"),
            arrondissement_number=json_data.get("arrondissement_number"),
            boundary_wkt=json_data.get("boundary_wkt"),
            description=json_data.get("description"),
            population=json_data.get("population"),
        )

    def to_json(self) -> dict:
        return {
            "name": self.name,
            "arrondissement_number": self.arrondissement_number,
            "boundary_wkt": self.boundary_wkt,
            "description": self.description,
            "population": self.population,
        }


class DistrictResponse(BaseModel):
    """Response model for district API."""

    name: str
    arrondissement_number: Optional[int] = None
    description: Optional[str] = None
    population: Optional[int] = None


class GetDistrictByPointRequest(BaseModel):
    """Request model for reverse geocoding - find which district contains a point."""

    latitude: float
    longitude: float
