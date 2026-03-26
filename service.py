from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException, status
from fastapi.responses import RedirectResponse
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
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return datetime.now()
    else:
        # Try to determine format based on first segment
        parts = date_string.split("-")
        if len(parts[0]) == 4:
            # Likely YYYY-MM-DD format
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        # Try DD-MM-YYYY format
        try:
            return datetime.strptime(date_string, "%d-%m-%Y")
        except ValueError:
            return datetime.now()

        # Fallback: try YYYY-MM-DD if not already tried
        if len(parts[0]) != 4:
            try:
                return datetime.strptime(date_string, "%Y-%m-%d")
            except ValueError:
                return datetime.now()

        return datetime.now()


async def get_tenders(request: Request, db: Session):

    query = db.query(models.Tenders)

    tenders_all = query.all()
    tenders_all = (
        [new_data.to_dict() for new_data in tenders_all] if tenders_all else tenders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_all": tenders_all},
    }
    return res


async def get_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    tenders_one = query.first()

    tenders_one = (
        (
            tenders_one.to_dict()
            if hasattr(tenders_one, "to_dict")
            else vars(tenders_one)
        )
        if tenders_one
        else tenders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_one": tenders_one},
    }
    return res


async def post_tenders(
    request: Request,
    db: Session,
    raw_data: schemas.PostTenders,
):
    title: str = raw_data.title
    department: str = raw_data.department
    value_max: float = raw_data.value_max
    deadline_dt: str = convert_to_datetime(raw_data.deadline_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "title": title,
        "value_max": value_max,
        "department": department,
        "deadline_dt": deadline_dt,
        "created_at_dt": created_at_dt,
    }
    new_tenders = models.Tenders(**record_to_be_added)
    db.add(new_tenders)
    db.commit()
    # db.refresh(new_tenders)
    tenders_inserted_record = new_tenders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_inserted_record": tenders_inserted_record},
    }
    return res


async def put_tenders_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutTendersId,
):
    id: Union[int, float] = raw_data.id
    title: str = raw_data.title
    department: str = raw_data.department
    value_max: float = raw_data.value_max
    deadline_dt: str = convert_to_datetime(raw_data.deadline_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))
    tenders_edited_record = query.first()

    if tenders_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "value_max": value_max,
            "department": department,
            "deadline_dt": deadline_dt,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(tenders_edited_record, key, value)

        db.commit()

        # db.refresh(tenders_edited_record)

        tenders_edited_record = (
            tenders_edited_record.to_dict()
            if hasattr(tenders_edited_record, "to_dict")
            else vars(tenders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_edited_record": tenders_edited_record},
    }
    return res


async def delete_tenders_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Tenders)
    query = query.filter(and_(models.Tenders.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tenders_deleted = record_to_delete.to_dict()
    else:
        tenders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tenders_deleted": tenders_deleted},
    }
    return res


async def get_alert_rules(request: Request, db: Session):

    query = db.query(models.AlertRules)

    alert_rules_all = query.all()
    alert_rules_all = (
        [new_data.to_dict() for new_data in alert_rules_all]
        if alert_rules_all
        else alert_rules_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_all": alert_rules_all},
    }
    return res


async def get_alert_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AlertRules)
    query = query.filter(and_(models.AlertRules.id == id))

    alert_rules_one = query.first()

    alert_rules_one = (
        (
            alert_rules_one.to_dict()
            if hasattr(alert_rules_one, "to_dict")
            else vars(alert_rules_one)
        )
        if alert_rules_one
        else alert_rules_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_one": alert_rules_one},
    }
    return res


async def post_alert_rules(
    request: Request,
    db: Session,
    raw_data: schemas.PostAlertRules,
):
    user_id: Union[int, float] = raw_data.user_id
    keywords: str = raw_data.keywords
    category: str = raw_data.category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "category": category,
        "keywords": keywords,
        "created_at_dt": created_at_dt,
    }
    new_alert_rules = models.AlertRules(**record_to_be_added)
    db.add(new_alert_rules)
    db.commit()
    # db.refresh(new_alert_rules)
    alert_rules_inserted_record = new_alert_rules.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_inserted_record": alert_rules_inserted_record},
    }
    return res


async def put_alert_rules_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAlertRulesId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    keywords: str = raw_data.keywords
    category: str = raw_data.category
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AlertRules)
    query = query.filter(and_(models.AlertRules.id == id))
    alert_rules_edited_record = query.first()

    if alert_rules_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "category": category,
            "keywords": keywords,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(alert_rules_edited_record, key, value)

        db.commit()

        # db.refresh(alert_rules_edited_record)

        alert_rules_edited_record = (
            alert_rules_edited_record.to_dict()
            if hasattr(alert_rules_edited_record, "to_dict")
            else vars(alert_rules_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_edited_record": alert_rules_edited_record},
    }
    return res


async def get_user_tenders(request: Request, db: Session):

    query = db.query(models.UserTenders)

    user_tenders_all = query.all()
    user_tenders_all = (
        [new_data.to_dict() for new_data in user_tenders_all]
        if user_tenders_all
        else user_tenders_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_tenders_all": user_tenders_all},
    }
    return res


async def get_user_tenders_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

    query = db.query(models.UserTenders)
    query = query.filter(and_(models.UserTenders.user_id == user_id))

    user_tenders_one = query.first()

    user_tenders_one = (
        (
            user_tenders_one.to_dict()
            if hasattr(user_tenders_one, "to_dict")
            else vars(user_tenders_one)
        )
        if user_tenders_one
        else user_tenders_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_tenders_one": user_tenders_one},
    }
    return res


async def post_user_tenders(
    request: Request,
    db: Session,
    raw_data: schemas.PostUserTenders,
):
    user_id: Union[int, float] = raw_data.user_id
    tender_id: Union[int, float] = raw_data.tender_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "status": status,
        "user_id": user_id,
        "tender_id": tender_id,
        "created_at_dt": created_at_dt,
    }
    new_user_tenders = models.UserTenders(**record_to_be_added)
    db.add(new_user_tenders)
    db.commit()
    # db.refresh(new_user_tenders)
    user_tenders_inserted_record = new_user_tenders.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_tenders_inserted_record": user_tenders_inserted_record},
    }
    return res


async def put_user_tenders_user_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUserTendersUserId,
):
    user_id: Union[int, float] = raw_data.user_id
    tender_id: Union[int, float] = raw_data.tender_id
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.UserTenders)
    query = query.filter(and_(models.UserTenders.user_id == user_id))
    user_tenders_edited_record = query.first()

    if user_tenders_edited_record:
        for key, value in {
            "status": status,
            "user_id": user_id,
            "tender_id": tender_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(user_tenders_edited_record, key, value)

        db.commit()

        # db.refresh(user_tenders_edited_record)

        user_tenders_edited_record = (
            user_tenders_edited_record.to_dict()
            if hasattr(user_tenders_edited_record, "to_dict")
            else vars(user_tenders_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_tenders_edited_record": user_tenders_edited_record},
    }
    return res


async def get_users(request: Request, db: Session):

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


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    organization: str = raw_data.organization
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "organization": organization,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    organization: str = raw_data.organization
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "organization": organization,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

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


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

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


async def delete_alert_rules_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.AlertRules)
    query = query.filter(and_(models.AlertRules.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        alert_rules_deleted = record_to_delete.to_dict()
    else:
        alert_rules_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"alert_rules_deleted": alert_rules_deleted},
    }
    return res


async def delete_user_tenders_user_id(
    request: Request, db: Session, user_id: Union[int, float]
):

    query = db.query(models.UserTenders)
    query = query.filter(and_(models.UserTenders.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        user_tenders_deleted = record_to_delete.to_dict()
    else:
        user_tenders_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"user_tenders_deleted": user_tenders_deleted},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_callback(
    request: Request, db: Session
):

    # define client

    try:
        print(f"callback: {request}")
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_login(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserLogin,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    oneRecord = query.first()

    oneRecord = (
        (oneRecord.to_dict() if hasattr(oneRecord, "to_dict") else vars(oneRecord))
        if oneRecord
        else oneRecord
    )

    if oneRecord:
        from passlib.hash import md5_crypt

        password_hash = oneRecord["password"]
        password_valid = md5_crypt.verify(password, password_hash)
        if password_valid:
            validated_password = True
        else:
            validated_password = False
    else:
        validated_password = False

    login_status: str = "Login initiated"

    if validated_password:

        login_status = "Login success"

    else:

        raise HTTPException(status_code=401, detail="Bad credentials.")

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    user_record = query.first()

    user_record = (
        (
            user_record.to_dict()
            if hasattr(user_record, "to_dict")
            else vars(user_record)
        )
        if user_record
        else user_record
    )

    import jwt
    from datetime import timezone

    secret_key = """8WxTToHUp1rJMN214dWQLV8B03FD-qSWsdahtZrCiwk="""
    bs_jwt_payload = {
        "exp": int(datetime.now(timezone.utc).timestamp() + 86400),
        "data": user_record,
    }

    generated_jwt = jwt.encode(bs_jwt_payload, secret_key, algorithm="HS256")

    login_status = "Login successful"

    res = {
        "status": 200,
        "message": "Login successful",
        "data": {"jwt": generated_jwt, "login_status": login_status},
    }
    return res


async def get_platform_auth_package_mayson_sso_auth_login_google(
    request: Request, db: Session
):

    # define client

    try:
        import httpx

        async def google_login():
            async with httpx.AsyncClient() as client:
                headers = {
                    "Authorization": "Bearer v4.public.eyJlbWFpbF9pZCI6ICJzYXVteWEuc2luZ2hAbm92b3N0YWNrLmNvbSIsICJ1c2VyX2lkIjogIjI4Mjk4MDE5MzE5NzRjMmVhMjcxYjFjYzIxNWEyYjY0IiwgIm9yZ19pZCI6ICJOQSIsICJzdGF0ZSI6ICJzaWdudXAiLCAicm9sZV9uYW1lIjogIk5BIiwgInJvbGVfaWQiOiAiTkEiLCAicGxhbl9pZCI6ICIxMDEiLCAiYWNjb3VudF92ZXJpZmllZCI6ICIxIiwgImFjY291bnRfc3RhdHVzIjogIjAiLCAidXNlcl9uYW1lIjogIjI4Mjk4MDE5MzE5NzRjMmVhMjcxYjFjYzIxNWEyYjY0IiwgInNpZ251cF9xdWVzdGlvbiI6IDAsICJ0b2tlbl9saW1pdCI6IG51bGwsICJ0b2tlbl90eXBlIjogImFjY2VzcyIsICJleHAiOiAxNzc1MTIzNjc4LCAiZXhwaXJ5X3RpbWUiOiAxNzc1MTIzNjc4fX5IIL9WWeyTGsMoQc4DmyTrCwfjlzItAhsUJ4UKxtrp5k7ObDwCCLZOLAXrKeBiP3cnm8kq4KPKPSEe5oH_DQE",
                    "Content-Type": "application/json",
                }

                res = await client.get(
                    "http://local.backstract.io/sigma/api/v1/sso/auth/google/login?collection_id=coll_ea86ef7c9e714088aa0f20d4ea97d84c",
                    headers=headers,
                )

            res.raise_for_status()
            print(res.json())

        google_login()
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"message": "success_response"},
    }
    return res


async def post_platform_auth_package_mayson_auth_user_register(
    request: Request,
    db: Session,
    raw_data: schemas.PostPlatformAuthPackageMaysonAuthUserRegister,
):
    email: str = raw_data.email
    password: str = raw_data.password

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.email == email))

    existing_record = query.first()

    existing_record = (
        (
            existing_record.to_dict()
            if hasattr(existing_record, "to_dict")
            else vars(existing_record)
        )
        if existing_record
        else existing_record
    )

    if existing_record:

        raise HTTPException(status_code=400, detail="User already exists.")
    else:
        pass

    from passlib.hash import md5_crypt

    encrypt_pass = md5_crypt.hash(password)

    record_to_be_added = {"email": email, "password": encrypt_pass}
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    post_user_record = new_users.to_dict()

    res = {"status": 200, "message": "User registered successfully", "data": {}}
    return res
