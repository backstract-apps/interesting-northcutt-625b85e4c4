from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Accounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    website: Optional[str]=None
    annual_revenue: Optional[float]=None
    created_at_dt: Optional[Any]=None


class ReadAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    website: Optional[str]=None
    annual_revenue: Optional[float]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Contacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    is_lead: Optional[int]=None


class ReadContacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    is_lead: Optional[int]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date_dt: Optional[datetime.date]=None


class ReadOpportunities(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    value: Optional[float]=None
    stage: Optional[str]=None
    expected_close_date_dt: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    owner_id: Optional[int]=None
    related_contact_id: Optional[int]=None
    related_opportunity_id: Optional[int]=None
    type: Optional[str]=None
    due_date_dt: Optional[Any]=None


class ReadActivities(BaseModel):
    owner_id: Optional[int]=None
    related_contact_id: Optional[int]=None
    related_opportunity_id: Optional[int]=None
    type: Optional[str]=None
    due_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostContacts(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    is_lead: Optional[int]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None
    expected_close_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOpportunitiesId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    value: Optional[Any]=None
    stage: Optional[str]=None
    expected_close_date_dt: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    website: Optional[str]=None
    annual_revenue: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    owner_id: Optional[int]=None
    related_contact_id: Optional[int]=None
    related_opportunity_id: Optional[int]=None
    type: Optional[str]=None
    due_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    related_contact_id: Optional[int]=None
    related_opportunity_id: Optional[int]=None
    type: Optional[str]=None
    due_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutContactsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    email: Optional[str]=None
    full_name: Optional[str]=None
    is_lead: Optional[int]=None

    class Config:
        from_attributes = True



class PutAccountsId(BaseModel):
    id: int = Field(...)
    owner_id: Optional[int]=None
    name: Optional[str]=None
    website: Optional[str]=None
    annual_revenue: Optional[Any]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContactsIdQueryParams(BaseModel):
    """Query parameter validation for get_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOpportunitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_opportunities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOpportunitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_opportunities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAccountsIdQueryParams(BaseModel):
    """Query parameter validation for get_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContactsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contacts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAccountsIdQueryParams(BaseModel):
    """Query parameter validation for delete_accounts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
