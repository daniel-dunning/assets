from pydantic import BaseModel, Field, validator
from typing import Optional, Literal
from datetime import datetime
from decimal import Decimal

class AssetCreate(BaseModel):
    """Model for creating a new financial asset"""
    name: str = Field(..., min_length=1, max_length=100, description="Name of the asset")
    type: Literal["stock", "bond", "crypto", "real_estate", "commodity", "cash", "other"] = Field(
        ..., description="Type of financial asset"
    )
    value: float = Field(..., gt=0, description="Current value of the asset in USD")
    
    @validator('name')
    def validate_name(cls, v):
        if not v.strip():
            raise ValueError('Asset name cannot be empty or only whitespace')
        return v.strip().title()
    
    @validator('value')
    def validate_value(cls, v):
        # Ensure value has reasonable precision (2 decimal places for currency)
        return round(v, 2)

class AssetUpdate(BaseModel):
    """Model for updating an existing financial asset"""
    name: Optional[str] = Field(None, min_length=1, max_length=100, description="Name of the asset")
    type: Optional[Literal["stock", "bond", "crypto", "real_estate", "commodity", "cash", "other"]] = Field(
        None, description="Type of financial asset"
    )
    value: Optional[float] = Field(None, gt=0, description="Current value of the asset in USD")
    
    @validator('name', pre=True)
    def validate_name(cls, v):
        if v is not None:
            if not v.strip():
                raise ValueError('Asset name cannot be empty or only whitespace')
            return v.strip().title()
        return v
    
    @validator('value', pre=True)
    def validate_value(cls, v):
        if v is not None:
            return round(v, 2)
        return v

class Asset(BaseModel):
    """Model representing a financial asset with metadata"""
    id: str = Field(..., description="Unique identifier for the asset")
    name: str = Field(..., description="Name of the asset")
    type: str = Field(..., description="Type of financial asset")
    value: float = Field(..., description="Current value of the asset in USD")
    created_at: datetime = Field(..., description="Timestamp when asset was created")
    updated_at: datetime = Field(..., description="Timestamp when asset was last updated")
    
    class Config:
        # Allow datetime objects to be serialized
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }

class AssetResponse(BaseModel):
    """Response model for API operations"""
    success: bool
    message: str
    data: Optional[Asset] = None

class AssetListResponse(BaseModel):
    """Response model for listing assets"""
    success: bool
    message: str
    data: list[Asset] = []
    total: int = 0