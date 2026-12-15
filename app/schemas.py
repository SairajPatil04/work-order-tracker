from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from enum import StrEnum

class WorkOrderStatus(StrEnum):
    OPEN = "Open"
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"


class WorkOrderCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    assigned_to: str = Field(min_length=1)
    status: WorkOrderStatus

    @field_validator("title", "description", "assigned_to")
    @classmethod
    def validate_not_blank(cls, value):
        if not value.strip():
            raise ValueError("Field cannot contain only whitespace")
        return value.strip()

    @field_validator("status", mode="before")
    @classmethod
    def normalize_status(cls, value):
        if isinstance(value, str):
            return value.strip().title()
        return value


class WorkOrderResponse(BaseModel):
    id: int
    title: str = Field(min_length=1)
    description: str = Field(min_length=1)
    assigned_to: str = Field(min_length=1)
    status: WorkOrderStatus
    created_at: datetime
    updated_at: datetime
    

class WorkOrderStatusUpdate(BaseModel):
    status: WorkOrderStatus = Field(min_length=1)
    @field_validator("status", mode="before")
    @classmethod
    def normalize_status(cls, value):
        if isinstance(value, str):
            return value.strip().title()
        return value

class WorkOrderSummaryRequest(BaseModel):
    description: str = Field(min_length = 1)
    @field_validator("description")
    @classmethod
    def validate_not_blank(cls, value):
        if not value.strip():
            raise ValueError("Field cannot contain only whitespace")
        return value.strip()

class WorkOrderSummaryResponse(BaseModel):
    summary: str = Field(min_length=1)