from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_contacts_id(db: Session, id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    contacts_one = query.first()

    contacts_one = (
        (
            contacts_one.to_dict()
            if hasattr(contacts_one, "to_dict")
            else vars(contacts_one)
        )
        if contacts_one
        else contacts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_one": contacts_one},
    }
    return res


async def post_contacts(db: Session, raw_data: schemas.PostContacts):
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    is_lead: int = raw_data.is_lead

    record_to_be_added = {
        "email": email,
        "is_lead": is_lead,
        "owner_id": owner_id,
        "full_name": full_name,
        "account_id": account_id,
    }
    new_contacts = models.Contacts(**record_to_be_added)
    db.add(new_contacts)
    db.commit()
    db.refresh(new_contacts)
    contacts_inserted_record = new_contacts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_inserted_record": contacts_inserted_record},
    }
    return res


async def get_opportunities_id(db: Session, id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.id == id))

    opportunities_one = query.first()

    opportunities_one = (
        (
            opportunities_one.to_dict()
            if hasattr(opportunities_one, "to_dict")
            else vars(opportunities_one)
        )
        if opportunities_one
        else opportunities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_one": opportunities_one},
    }
    return res


async def post_opportunities(db: Session, raw_data: schemas.PostOpportunities):
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    value: float = raw_data.value
    stage: str = raw_data.stage
    expected_close_date_dt: datetime.date = convert_to_datetime(
        raw_data.expected_close_date_dt
    )

    record_to_be_added = {
        "stage": stage,
        "value": value,
        "owner_id": owner_id,
        "account_id": account_id,
        "expected_close_date_dt": expected_close_date_dt,
    }
    new_opportunities = models.Opportunities(**record_to_be_added)
    db.add(new_opportunities)
    db.commit()
    db.refresh(new_opportunities)
    opportunities_inserted_record = new_opportunities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_inserted_record": opportunities_inserted_record},
    }
    return res


async def put_opportunities_id(db: Session, raw_data: schemas.PutOpportunitiesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    value: float = raw_data.value
    stage: str = raw_data.stage
    expected_close_date_dt: datetime.date = convert_to_datetime(
        raw_data.expected_close_date_dt
    )

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.id == id))
    opportunities_edited_record = query.first()

    if opportunities_edited_record:
        for key, value in {
            "id": id,
            "stage": stage,
            "value": value,
            "owner_id": owner_id,
            "account_id": account_id,
            "expected_close_date_dt": expected_close_date_dt,
        }.items():
            setattr(opportunities_edited_record, key, value)

        db.commit()
        db.refresh(opportunities_edited_record)

        opportunities_edited_record = (
            opportunities_edited_record.to_dict()
            if hasattr(opportunities_edited_record, "to_dict")
            else vars(opportunities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_edited_record": opportunities_edited_record},
    }
    return res


async def delete_opportunities_id(db: Session, id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        opportunities_deleted = record_to_delete.to_dict()
    else:
        opportunities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_deleted": opportunities_deleted},
    }
    return res


async def post_accounts(db: Session, raw_data: schemas.PostAccounts):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    website: str = raw_data.website
    annual_revenue: float = raw_data.annual_revenue
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "website": website,
        "owner_id": owner_id,
        "created_at_dt": created_at_dt,
        "annual_revenue": annual_revenue,
    }
    new_accounts = models.Accounts(**record_to_be_added)
    db.add(new_accounts)
    db.commit()
    db.refresh(new_accounts)
    accounts_inserted_record = new_accounts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_inserted_record": accounts_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_accounts_id(db: Session, id: int):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    accounts_one = query.first()

    accounts_one = (
        (
            accounts_one.to_dict()
            if hasattr(accounts_one, "to_dict")
            else vars(accounts_one)
        )
        if accounts_one
        else accounts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_one": accounts_one},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    owner_id: int = raw_data.owner_id
    related_contact_id: int = raw_data.related_contact_id
    related_opportunity_id: int = raw_data.related_opportunity_id
    type: str = raw_data.type
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)

    record_to_be_added = {
        "type": type,
        "owner_id": owner_id,
        "due_date_dt": due_date_dt,
        "related_contact_id": related_contact_id,
        "related_opportunity_id": related_opportunity_id,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    related_contact_id: int = raw_data.related_contact_id
    related_opportunity_id: int = raw_data.related_opportunity_id
    type: str = raw_data.type
    due_date_dt: str = convert_to_datetime(raw_data.due_date_dt)

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "owner_id": owner_id,
            "due_date_dt": due_date_dt,
            "related_contact_id": related_contact_id,
            "related_opportunity_id": related_opportunity_id,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def put_contacts_id(db: Session, raw_data: schemas.PutContactsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    email: str = raw_data.email
    full_name: str = raw_data.full_name
    is_lead: int = raw_data.is_lead

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))
    contacts_edited_record = query.first()

    if contacts_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_lead": is_lead,
            "owner_id": owner_id,
            "full_name": full_name,
            "account_id": account_id,
        }.items():
            setattr(contacts_edited_record, key, value)

        db.commit()
        db.refresh(contacts_edited_record)

        contacts_edited_record = (
            contacts_edited_record.to_dict()
            if hasattr(contacts_edited_record, "to_dict")
            else vars(contacts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_edited_record": contacts_edited_record},
    }
    return res


async def delete_contacts_id(db: Session, id: int):

    query = db.query(models.Contacts)
    query = query.filter(and_(models.Contacts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contacts_deleted = record_to_delete.to_dict()
    else:
        contacts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_deleted": contacts_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_opportunities(db: Session):

    query = db.query(models.Opportunities)

    opportunities_all = query.all()
    opportunities_all = (
        [new_data.to_dict() for new_data in opportunities_all]
        if opportunities_all
        else opportunities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_all": opportunities_all},
    }
    return res


async def get_contacts(db: Session):

    query = db.query(models.Contacts)

    contacts_all = query.all()
    contacts_all = (
        [new_data.to_dict() for new_data in contacts_all]
        if contacts_all
        else contacts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contacts_all": contacts_all},
    }
    return res


async def delete_accounts_id(db: Session, id: int):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        accounts_deleted = record_to_delete.to_dict()
    else:
        accounts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_deleted": accounts_deleted},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def get_accounts(db: Session):

    query = db.query(models.Accounts)

    accounts_all = query.all()
    accounts_all = (
        [new_data.to_dict() for new_data in accounts_all]
        if accounts_all
        else accounts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_all": accounts_all},
    }
    return res


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def put_accounts_id(db: Session, raw_data: schemas.PutAccountsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    website: str = raw_data.website
    annual_revenue: float = raw_data.annual_revenue
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))
    accounts_edited_record = query.first()

    if accounts_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "website": website,
            "owner_id": owner_id,
            "created_at_dt": created_at_dt,
            "annual_revenue": annual_revenue,
        }.items():
            setattr(accounts_edited_record, key, value)

        db.commit()
        db.refresh(accounts_edited_record)

        accounts_edited_record = (
            accounts_edited_record.to_dict()
            if hasattr(accounts_edited_record, "to_dict")
            else vars(accounts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_edited_record": accounts_edited_record},
    }
    return res
