from sqlalchemy import Column, String, Enum, Text, Integer
from sqlalchemy.orm import relationship
import enum
from .base import BaseModel


class UserRole(str, enum.Enum):
    ADMIN = "admin"
    ANALYST = "analyst"
    ENGINEER = "engineer"
    EXEC = "exec"


class UserStatus(str, enum.Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"


class User(BaseModel):
    __tablename__ = "users"
    
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    first_name = Column(String(100))
    last_name = Column(String(100))
    role = Column(Enum(UserRole), default=UserRole.ANALYST)
    status = Column(Enum(UserStatus), default=UserStatus.ACTIVE)
    organization_id = Column(Integer, nullable=True)
    
    # Relationships
    process_flows = relationship("ProcessFlow", back_populates="user")
    reports = relationship("Report", back_populates="user")
    tasks = relationship("Task", back_populates="user")
    
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>" 