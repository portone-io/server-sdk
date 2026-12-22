from __future__ import annotations
import httpx
import json
from httpx import AsyncClient, Client as SyncClient
from ...._user_agent import USER_AGENT
from typing import Optional
from ...errors import ForbiddenError, InvalidRequestError, SubscriptionInvoiceEmailSenderDomainNotVerifiedError, SubscriptionInvoiceEmailTemplateActiveError, SubscriptionInvoiceEmailTemplateNameAlreadyExistsError, SubscriptionInvoiceEmailTemplateNotFoundError, UnauthorizedError, UnknownError
from ...common.forbidden_error import _deserialize_forbidden_error
from ...common.invalid_request_error import _deserialize_invalid_request_error
from ...subscription.invoice_email_template.subscription_invoice_email_sender_domain_not_verified_error import _deserialize_subscription_invoice_email_sender_domain_not_verified_error
from ...subscription.invoice_email_template.subscription_invoice_email_template_active_error import _deserialize_subscription_invoice_email_template_active_error
from ...subscription.invoice_email_template.subscription_invoice_email_template_name_already_exists_error import _deserialize_subscription_invoice_email_template_name_already_exists_error
from ...subscription.invoice_email_template.subscription_invoice_email_template_not_found_error import _deserialize_subscription_invoice_email_template_not_found_error
from ...common.unauthorized_error import _deserialize_unauthorized_error
from ...subscription.invoice_email_template.activate_subscription_invoice_email_template_response import ActivateSubscriptionInvoiceEmailTemplateResponse, _deserialize_activate_subscription_invoice_email_template_response, _serialize_activate_subscription_invoice_email_template_response
from ...subscription.invoice_email_template.create_subscription_invoice_email_template_response import CreateSubscriptionInvoiceEmailTemplateResponse, _deserialize_create_subscription_invoice_email_template_response, _serialize_create_subscription_invoice_email_template_response
from ...subscription.invoice_email_template.deactivate_subscription_invoice_email_template_response import DeactivateSubscriptionInvoiceEmailTemplateResponse, _deserialize_deactivate_subscription_invoice_email_template_response, _serialize_deactivate_subscription_invoice_email_template_response
from ...subscription.invoice_email_template.delete_subscription_invoice_email_template_response import DeleteSubscriptionInvoiceEmailTemplateResponse, _deserialize_delete_subscription_invoice_email_template_response, _serialize_delete_subscription_invoice_email_template_response
from ...subscription.invoice_email_template.get_subscription_invoice_email_template_response import GetSubscriptionInvoiceEmailTemplateResponse, _deserialize_get_subscription_invoice_email_template_response, _serialize_get_subscription_invoice_email_template_response
from ...subscription.invoice_email_template.get_subscription_invoice_email_templates_response import GetSubscriptionInvoiceEmailTemplatesResponse, _deserialize_get_subscription_invoice_email_templates_response, _serialize_get_subscription_invoice_email_templates_response
from ...common.page_input import PageInput, _deserialize_page_input, _serialize_page_input
from ...common.subscription_invoice_email_event_type import SubscriptionInvoiceEmailEventType, _deserialize_subscription_invoice_email_event_type, _serialize_subscription_invoice_email_event_type
from ...subscription.invoice_email_template.subscription_invoice_email_from_email import SubscriptionInvoiceEmailFromEmail, _deserialize_subscription_invoice_email_from_email, _serialize_subscription_invoice_email_from_email
from ...subscription.invoice_email_template.subscription_invoice_email_senders import SubscriptionInvoiceEmailSenders, _deserialize_subscription_invoice_email_senders, _serialize_subscription_invoice_email_senders
from ...subscription.invoice_email_template.update_subscription_invoice_email_template_body_senders import UpdateSubscriptionInvoiceEmailTemplateBodySenders, _deserialize_update_subscription_invoice_email_template_body_senders, _serialize_update_subscription_invoice_email_template_body_senders
from ...subscription.invoice_email_template.update_subscription_invoice_email_template_response import UpdateSubscriptionInvoiceEmailTemplateResponse, _deserialize_update_subscription_invoice_email_template_response, _serialize_update_subscription_invoice_email_template_response
from ...._api_path import encode_path_parameter
class InvoiceEmailTemplateClient:
    _secret: str
    _base_url: str
    _store_id: Optional[str]
    _async_client: AsyncClient
    _sync_client: SyncClient

    def __init__(self, *, secret: str, base_url: str = "https://api.portone.io", store_id: Optional[str] = None):
        """
        API Secret을 사용해 포트원 API 클라이언트를 생성합니다.

        Args:
            secret (str): 포트원 API Secret입니다.
            base_url (str, optional): 포트원 REST API 주소입니다. 기본값은 `"https://api.portone.io"`입니다.
            store_id: 하위 상점에 대해 기능을 사용할 때 필요한 하위 상점의 ID입니다.
            """
        self._secret = secret
        self._base_url = base_url
        self._store_id = store_id
        self._async_client = AsyncClient(timeout=60.0)
        self._sync_client = SyncClient(timeout=60.0)
    def get_subscription_invoice_email_templates(
        self,
        *,
        page: PageInput,
    ) -> GetSubscriptionInvoiceEmailTemplatesResponse:
        """인보이스 메일 템플릿 다건 조회

        상점의 인보이스 메일 템플릿 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보


        Raises:
            GetSubscriptionInvoiceEmailTemplatesError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/invoice-email-templates",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoice_email_templates_response(response.json())
    async def get_subscription_invoice_email_templates_async(
        self,
        *,
        page: PageInput,
    ) -> GetSubscriptionInvoiceEmailTemplatesResponse:
        """인보이스 메일 템플릿 다건 조회

        상점의 인보이스 메일 템플릿 리스트를 조회합니다.

        Args:
            page (PageInput):
                페이지 정보


        Raises:
            GetSubscriptionInvoiceEmailTemplatesError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["page"] = _serialize_page_input(page)
        query = []
        query.append(("requestBody", json.dumps(request_body)))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/invoice-email-templates",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoice_email_templates_response(response.json())
    def create_subscription_invoice_email_template(
        self,
        *,
        name: str,
        logo_image_url: Optional[str] = None,
        senders: SubscriptionInvoiceEmailSenders,
        from_email: SubscriptionInvoiceEmailFromEmail,
        events: list[SubscriptionInvoiceEmailEventType],
    ) -> CreateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 생성

        인보이스 메일 템플릿을 생성합니다. 생성한 템플릿은 비활성 상태입니다.

        Args:
            name (str):
                템플릿 이름
            logo_image_url (str, optional):
                로고 이미지 주소

                메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다.
            senders (SubscriptionInvoiceEmailSenders):
                발신자 정보
            from_email (SubscriptionInvoiceEmailFromEmail):
                발신 이메일
            events (list[SubscriptionInvoiceEmailEventType]):
                보낼 메일 유형


        Raises:
            CreateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["name"] = name
        if logo_image_url is not None:
            request_body["logoImageUrl"] = logo_image_url
        request_body["senders"] = _serialize_subscription_invoice_email_senders(senders)
        request_body["fromEmail"] = _serialize_subscription_invoice_email_from_email(from_email)
        request_body["events"] = [_serialize_subscription_invoice_email_event_type(item) for item in events]
        query = []
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoice-email-templates",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
            json=request_body,
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_name_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNameAlreadyExistsError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_invoice_email_template_response(response.json())
    async def create_subscription_invoice_email_template_async(
        self,
        *,
        name: str,
        logo_image_url: Optional[str] = None,
        senders: SubscriptionInvoiceEmailSenders,
        from_email: SubscriptionInvoiceEmailFromEmail,
        events: list[SubscriptionInvoiceEmailEventType],
    ) -> CreateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 생성

        인보이스 메일 템플릿을 생성합니다. 생성한 템플릿은 비활성 상태입니다.

        Args:
            name (str):
                템플릿 이름
            logo_image_url (str, optional):
                로고 이미지 주소

                메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다.
            senders (SubscriptionInvoiceEmailSenders):
                발신자 정보
            from_email (SubscriptionInvoiceEmailFromEmail):
                발신 이메일
            events (list[SubscriptionInvoiceEmailEventType]):
                보낼 메일 유형


        Raises:
            CreateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        request_body["name"] = name
        if logo_image_url is not None:
            request_body["logoImageUrl"] = logo_image_url
        request_body["senders"] = _serialize_subscription_invoice_email_senders(senders)
        request_body["fromEmail"] = _serialize_subscription_invoice_email_from_email(from_email)
        request_body["events"] = [_serialize_subscription_invoice_email_event_type(item) for item in events]
        query = []
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoice-email-templates",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
            json=request_body,
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_name_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNameAlreadyExistsError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_create_subscription_invoice_email_template_response(response.json())
    def get_subscription_invoice_email_template(
        self,
        *,
        invoice_email_template_id: str,
    ) -> GetSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 조회

        주어진 아이디로 인보이스 메일 템플릿을 조회합니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            GetSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "GET",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoice_email_template_response(response.json())
    async def get_subscription_invoice_email_template_async(
        self,
        *,
        invoice_email_template_id: str,
    ) -> GetSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 조회

        주어진 아이디로 인보이스 메일 템플릿을 조회합니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            GetSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "GET",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_get_subscription_invoice_email_template_response(response.json())
    def delete_subscription_invoice_email_template(
        self,
        *,
        invoice_email_template_id: str,
    ) -> DeleteSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 삭제

        인보이스 메일 템플릿을 삭제합니다. 활성 템플릿은 비활성화한 뒤 삭제할 수 있습니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            DeleteSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "DELETE",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_active_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateActiveError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_delete_subscription_invoice_email_template_response(response.json())
    async def delete_subscription_invoice_email_template_async(
        self,
        *,
        invoice_email_template_id: str,
    ) -> DeleteSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 삭제

        인보이스 메일 템플릿을 삭제합니다. 활성 템플릿은 비활성화한 뒤 삭제할 수 있습니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            DeleteSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "DELETE",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_active_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateActiveError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_delete_subscription_invoice_email_template_response(response.json())
    def update_subscription_invoice_email_template(
        self,
        *,
        invoice_email_template_id: str,
        name: Optional[str] = None,
        logo_image_url: Optional[str] = None,
        senders: Optional[UpdateSubscriptionInvoiceEmailTemplateBodySenders] = None,
        from_email: Optional[SubscriptionInvoiceEmailFromEmail] = None,
        events: Optional[list[SubscriptionInvoiceEmailEventType]] = None,
    ) -> UpdateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 수정

        인보이스 메일 템플릿을 수정합니다. 입력하지 않은 필드는 기존 값을 유지합니다. 활성 템플릿의 발신 이메일을 우리 회사 이메일로 바꾸려면 상점에 인증된 발신 도메인이 있어야 합니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디
            name (str, optional):
                템플릿 이름
            logo_image_url (str, optional):
                로고 이미지 주소

                메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다. null을 보내면 지웁니다.
            senders (UpdateSubscriptionInvoiceEmailTemplateBodySenders, optional):
                발신자 정보
            from_email (SubscriptionInvoiceEmailFromEmail, optional):
                발신 이메일

                입력한 값으로 교체합니다.
            events (list[SubscriptionInvoiceEmailEventType], optional):
                보낼 메일 유형

                입력한 값으로 전체를 교체합니다.


        Raises:
            UpdateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        if logo_image_url is not None:
            request_body["logoImageUrl"] = logo_image_url
        if senders is not None:
            request_body["senders"] = _serialize_update_subscription_invoice_email_template_body_senders(senders)
        if from_email is not None:
            request_body["fromEmail"] = _serialize_subscription_invoice_email_from_email(from_email)
        if events is not None:
            request_body["events"] = [_serialize_subscription_invoice_email_event_type(item) for item in events]
        query = []
        response = self._sync_client.request(
            "PATCH",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
            json=request_body,
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_sender_domain_not_verified_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailSenderDomainNotVerifiedError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_name_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNameAlreadyExistsError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_invoice_email_template_response(response.json())
    async def update_subscription_invoice_email_template_async(
        self,
        *,
        invoice_email_template_id: str,
        name: Optional[str] = None,
        logo_image_url: Optional[str] = None,
        senders: Optional[UpdateSubscriptionInvoiceEmailTemplateBodySenders] = None,
        from_email: Optional[SubscriptionInvoiceEmailFromEmail] = None,
        events: Optional[list[SubscriptionInvoiceEmailEventType]] = None,
    ) -> UpdateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 수정

        인보이스 메일 템플릿을 수정합니다. 입력하지 않은 필드는 기존 값을 유지합니다. 활성 템플릿의 발신 이메일을 우리 회사 이메일로 바꾸려면 상점에 인증된 발신 도메인이 있어야 합니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디
            name (str, optional):
                템플릿 이름
            logo_image_url (str, optional):
                로고 이미지 주소

                메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다. null을 보내면 지웁니다.
            senders (UpdateSubscriptionInvoiceEmailTemplateBodySenders, optional):
                발신자 정보
            from_email (SubscriptionInvoiceEmailFromEmail, optional):
                발신 이메일

                입력한 값으로 교체합니다.
            events (list[SubscriptionInvoiceEmailEventType], optional):
                보낼 메일 유형

                입력한 값으로 전체를 교체합니다.


        Raises:
            UpdateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        request_body = {}
        if self._store_id is not None:
            request_body["storeId"] = self._store_id
        if name is not None:
            request_body["name"] = name
        if logo_image_url is not None:
            request_body["logoImageUrl"] = logo_image_url
        if senders is not None:
            request_body["senders"] = _serialize_update_subscription_invoice_email_template_body_senders(senders)
        if from_email is not None:
            request_body["fromEmail"] = _serialize_subscription_invoice_email_from_email(from_email)
        if events is not None:
            request_body["events"] = [_serialize_subscription_invoice_email_event_type(item) for item in events]
        query = []
        response = await self._async_client.request(
            "PATCH",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
            json=request_body,
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_sender_domain_not_verified_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailSenderDomainNotVerifiedError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_name_already_exists_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNameAlreadyExistsError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_update_subscription_invoice_email_template_response(response.json())
    def activate_subscription_invoice_email_template(
        self,
        *,
        invoice_email_template_id: str,
    ) -> ActivateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 활성화

        템플릿을 활성화합니다. 상점의 다른 활성 템플릿은 비활성화됩니다. 발신 이메일이 우리 회사 이메일인 템플릿은 상점에 인증된 발신 도메인이 있어야 활성화할 수 있습니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            ActivateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}/activate",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_sender_domain_not_verified_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailSenderDomainNotVerifiedError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_activate_subscription_invoice_email_template_response(response.json())
    async def activate_subscription_invoice_email_template_async(
        self,
        *,
        invoice_email_template_id: str,
    ) -> ActivateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 활성화

        템플릿을 활성화합니다. 상점의 다른 활성 템플릿은 비활성화됩니다. 발신 이메일이 우리 회사 이메일인 템플릿은 상점에 인증된 발신 도메인이 있어야 활성화할 수 있습니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            ActivateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}/activate",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_sender_domain_not_verified_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailSenderDomainNotVerifiedError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_activate_subscription_invoice_email_template_response(response.json())
    def deactivate_subscription_invoice_email_template(
        self,
        *,
        invoice_email_template_id: str,
    ) -> DeactivateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 비활성화

        템플릿을 비활성화합니다. 활성 템플릿이 없으면 인보이스 메일을 보내지 않습니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            DeactivateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = self._sync_client.request(
            "POST",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}/deactivate",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_deactivate_subscription_invoice_email_template_response(response.json())
    async def deactivate_subscription_invoice_email_template_async(
        self,
        *,
        invoice_email_template_id: str,
    ) -> DeactivateSubscriptionInvoiceEmailTemplateResponse:
        """인보이스 메일 템플릿 비활성화

        템플릿을 비활성화합니다. 활성 템플릿이 없으면 인보이스 메일을 보내지 않습니다.

        Args:
            invoice_email_template_id (str):
                인보이스 메일 템플릿 아이디


        Raises:
            DeactivateSubscriptionInvoiceEmailTemplateError: API 호출이 실패한 경우
            ValueError: 현재 SDK 버전에서 지원하지 않는 API 응답을 받은 경우
        """
        query = []
        if self._store_id is not None:
            query.append(("storeId", self._store_id))
        response = await self._async_client.request(
            "POST",
            f"{self._base_url}/invoice-email-templates/{encode_path_parameter(invoice_email_template_id)}/deactivate",
            params=query,
            headers={
                "Authorization": f"PortOne {self._secret}",
                "User-Agent": USER_AGENT,
            },
        )
        if response.status_code != 200:
            error_response = response.json()
            error = None
            try:
                error = _deserialize_forbidden_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise ForbiddenError(error)
            try:
                error = _deserialize_invalid_request_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise InvalidRequestError(error)
            try:
                error = _deserialize_subscription_invoice_email_template_not_found_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise SubscriptionInvoiceEmailTemplateNotFoundError(error)
            try:
                error = _deserialize_unauthorized_error(error_response)
            except Exception:
                pass
            if error is not None:
                raise UnauthorizedError(error)
            raise UnknownError(error_response)
        return _deserialize_deactivate_subscription_invoice_email_template_response(response.json())
