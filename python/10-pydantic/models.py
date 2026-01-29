"""
Data Validation with Pydantic
Study notes on data modeling
"""

from pydantic import (
    BaseModel, 
    Field, 
    EmailStr, 
    validator,
    field_validator,
    model_validator,
    ConfigDict,
    computed_field
)
from typing import List, Optional, Annotated
from datetime import datetime, date
from enum import Enum
from decimal import Decimal


# ============================================================================
# BASIC MODELS
# ============================================================================

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"


class Address(BaseModel):
    """Nested model for addresses."""
    street: str
    city: str
    country: str = "Brazil"
    zip_code: Optional[str] = None


class User(BaseModel):
    """User model with validation."""
    
    model_config = ConfigDict(
        str_strip_whitespace=True,
        validate_assignment=True,
        extra="forbid",
    )
    
    id: int
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(..., ge=0, le=150)
    role: UserRole = UserRole.USER
    balance: Decimal = Field(default=Decimal("0.00"), decimal_places=2)
    address: Optional[Address] = None
    tags: List[str] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    
    @field_validator("name")
    @classmethod
    def name_must_be_title_case(cls, v: str) -> str:
        return v.title()
    
    @field_validator("tags")
    @classmethod
    def lowercase_tags(cls, v: List[str]) -> List[str]:
        return [tag.lower() for tag in v]
    
    @model_validator(mode="after")
    def check_admin_age(self) -> "User":
        if self.role == UserRole.ADMIN and self.age < 18:
            raise ValueError("Admin must be at least 18 years old")
        return self
    
    @computed_field
    @property
    def display_name(self) -> str:
        return f"{self.name} ({self.role.value})"


# ============================================================================
# REQUEST/RESPONSE MODELS
# ============================================================================

class UserCreate(BaseModel):
    """Model for creating users (input)."""
    name: str = Field(..., min_length=2)
    email: EmailStr
    password: str = Field(..., min_length=8)
    age: int = Field(..., ge=13)
    
    @field_validator("password")
    @classmethod
    def password_strength(cls, v: str) -> str:
        if not any(c.isupper() for c in v):
            raise ValueError("Password must contain uppercase")
        if not any(c.isdigit() for c in v):
            raise ValueError("Password must contain digit")
        return v


class UserResponse(BaseModel):
    """Model for user response (output)."""
    id: int
    name: str
    email: EmailStr
    role: UserRole
    created_at: datetime
    
    model_config = ConfigDict(from_attributes=True)


class PaginatedResponse(BaseModel):
    """Generic paginated response."""
    items: List[UserResponse]
    total: int
    page: int
    per_page: int
    
    @computed_field
    @property
    def total_pages(self) -> int:
        return (self.total + self.per_page - 1) // self.per_page


# ============================================================================
# API MODELS
# ============================================================================

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    price: Decimal = Field(..., gt=0, decimal_places=2)
    quantity: int = Field(..., ge=0)
    category: str
    is_active: bool = True


class OrderItem(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    unit_price: Decimal


class Order(BaseModel):
    id: int
    customer_id: int
    items: List[OrderItem]
    status: str = "pending"
    created_at: datetime = Field(default_factory=datetime.now)
    
    @computed_field
    @property
    def total(self) -> Decimal:
        return sum(
            item.quantity * item.unit_price 
            for item in self.items
        )


# ============================================================================
# SETTINGS MODEL
# ============================================================================

class DatabaseSettings(BaseModel):
    host: str = "localhost"
    port: int = 5432
    name: str
    user: str
    password: str
    
    @property
    def url(self) -> str:
        return f"postgresql://{self.user}:{self.password}@{self.host}:{self.port}/{self.name}"


class AppSettings(BaseModel):
    """Application settings from environment."""
    app_name: str = "MyApp"
    debug: bool = False
    api_key: str
    database: DatabaseSettings
    allowed_origins: List[str] = ["http://localhost:3000"]


# ============================================================================
# USAGE EXAMPLES
# ============================================================================

if __name__ == "__main__":
    # Create user
    user = User(
        id=1,
        name="  john doe  ",  # Will be stripped and title-cased
        email="john@example.com",
        age=25,
        tags=["PYTHON", "FastAPI"],  # Will be lowercased
        address=Address(street="123 Main St", city="São Paulo")
    )
    
    print(f"User: {user.display_name}")
    print(f"Email: {user.email}")
    print(f"Tags: {user.tags}")
    print(f"Address: {user.address.city}")
    
    # Validation error
    try:
        invalid_user = User(
            id=2,
            name="x",  # Too short
            email="invalid",  # Invalid email
            age=200  # Too old
        )
    except Exception as e:
        print(f"\nValidation Error: {e}")
    
    # Serialize to JSON
    print(f"\nJSON: {user.model_dump_json(indent=2)}")
    
    # Parse from dict
    data = {
        "id": 3,
        "name": "alice",
        "email": "alice@test.com",
        "age": 30
    }
    user_from_dict = User.model_validate(data)
    print(f"\nFrom dict: {user_from_dict.name}")
