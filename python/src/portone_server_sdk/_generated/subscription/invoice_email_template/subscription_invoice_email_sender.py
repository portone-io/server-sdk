from __future__ import annotations
from dataclasses import field
from typing import Any, Optional
from dataclasses import dataclass, field

@dataclass
class SubscriptionInvoiceEmailSender:
    """인보이스 메일 발신자 정보

    메일 본문 하단에 표시됩니다. 이메일은 회신 주소로도 씁니다.
    """
    company_name: Optional[str] = field(default=None)
    """상호
    """
    business_registration_number: Optional[str] = field(default=None)
    """사업자등록번호
    """
    address: Optional[str] = field(default=None)
    """주소
    """
    email: Optional[str] = field(default=None)
    """이메일
    """
    website_url: Optional[str] = field(default=None)
    """웹사이트 주소
    """
    phone_number: Optional[str] = field(default=None)
    """전화번호
    """


def _serialize_subscription_invoice_email_sender(obj: SubscriptionInvoiceEmailSender) -> Any:
    if isinstance(obj, dict):
        return obj
    entity = {}
    if obj.company_name is not None:
        entity["companyName"] = obj.company_name
    if obj.business_registration_number is not None:
        entity["businessRegistrationNumber"] = obj.business_registration_number
    if obj.address is not None:
        entity["address"] = obj.address
    if obj.email is not None:
        entity["email"] = obj.email
    if obj.website_url is not None:
        entity["websiteUrl"] = obj.website_url
    if obj.phone_number is not None:
        entity["phoneNumber"] = obj.phone_number
    return entity


def _deserialize_subscription_invoice_email_sender(obj: Any) -> SubscriptionInvoiceEmailSender:
    if not isinstance(obj, dict):
        raise ValueError("Expected dict for obj")
    if "companyName" in obj:
        company_name = obj["companyName"]
        if not isinstance(company_name, str):
            raise ValueError("Expected str for company_name")
    else:
        company_name = None
    if "businessRegistrationNumber" in obj:
        business_registration_number = obj["businessRegistrationNumber"]
        if not isinstance(business_registration_number, str):
            raise ValueError("Expected str for business_registration_number")
    else:
        business_registration_number = None
    if "address" in obj:
        address = obj["address"]
        if not isinstance(address, str):
            raise ValueError("Expected str for address")
    else:
        address = None
    if "email" in obj:
        email = obj["email"]
        if not isinstance(email, str):
            raise ValueError("Expected str for email")
    else:
        email = None
    if "websiteUrl" in obj:
        website_url = obj["websiteUrl"]
        if not isinstance(website_url, str):
            raise ValueError("Expected str for website_url")
    else:
        website_url = None
    if "phoneNumber" in obj:
        phone_number = obj["phoneNumber"]
        if not isinstance(phone_number, str):
            raise ValueError("Expected str for phone_number")
    else:
        phone_number = None
    return SubscriptionInvoiceEmailSender(company_name, business_registration_number, address, email, website_url, phone_number)
