import { InvoiceEmailTemplateError } from "./InvoiceEmailTemplateError"
import type { Unrecognized } from "./../../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../../client"
import type { ActivateSubscriptionInvoiceEmailTemplateResponse } from "../../../generated/subscription/invoiceEmailTemplate/ActivateSubscriptionInvoiceEmailTemplateResponse"
import type { CreateSubscriptionInvoiceEmailTemplateResponse } from "../../../generated/subscription/invoiceEmailTemplate/CreateSubscriptionInvoiceEmailTemplateResponse"
import type { DeactivateSubscriptionInvoiceEmailTemplateResponse } from "../../../generated/subscription/invoiceEmailTemplate/DeactivateSubscriptionInvoiceEmailTemplateResponse"
import type { DeleteSubscriptionInvoiceEmailTemplateResponse } from "../../../generated/subscription/invoiceEmailTemplate/DeleteSubscriptionInvoiceEmailTemplateResponse"
import type { ForbiddenError } from "../../../generated/common/ForbiddenError"
import type { GetSubscriptionInvoiceEmailTemplateResponse } from "../../../generated/subscription/invoiceEmailTemplate/GetSubscriptionInvoiceEmailTemplateResponse"
import type { GetSubscriptionInvoiceEmailTemplatesResponse } from "../../../generated/subscription/invoiceEmailTemplate/GetSubscriptionInvoiceEmailTemplatesResponse"
import type { InvalidRequestError } from "../../../generated/common/InvalidRequestError"
import type { PageInput } from "../../../generated/common/PageInput"
import type { SubscriptionInvoiceEmailEventType } from "../../../generated/common/SubscriptionInvoiceEmailEventType"
import type { SubscriptionInvoiceEmailFromEmail } from "../../../generated/subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailFromEmail"
import type { SubscriptionInvoiceEmailSenderDomainNotVerifiedError } from "../../../generated/subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailSenderDomainNotVerifiedError"
import type { SubscriptionInvoiceEmailSenders } from "../../../generated/subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailSenders"
import type { SubscriptionInvoiceEmailTemplateActiveError } from "../../../generated/subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplateActiveError"
import type { SubscriptionInvoiceEmailTemplateNameAlreadyExistsError } from "../../../generated/subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplateNameAlreadyExistsError"
import type { SubscriptionInvoiceEmailTemplateNotFoundError } from "../../../generated/subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplateNotFoundError"
import type { UnauthorizedError } from "../../../generated/common/UnauthorizedError"
import type { UpdateSubscriptionInvoiceEmailTemplateBodySenders } from "../../../generated/subscription/invoiceEmailTemplate/UpdateSubscriptionInvoiceEmailTemplateBodySenders"
import type { UpdateSubscriptionInvoiceEmailTemplateResponse } from "../../../generated/subscription/invoiceEmailTemplate/UpdateSubscriptionInvoiceEmailTemplateResponse"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function InvoiceEmailTemplateClient(init: PortOneClientInit): InvoiceEmailTemplateClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		getSubscriptionInvoiceEmailTemplates: async (
			options: {
				storeId?: string,
				page: PageInput,
			}
		): Promise<GetSubscriptionInvoiceEmailTemplatesResponse> => {
			const {
				storeId,
				page,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoice-email-templates?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionInvoiceEmailTemplatesError(await response.json())
			}
			return response.json()
		},
		createSubscriptionInvoiceEmailTemplate: async (
			options: {
				storeId?: string,
				name: string,
				logoImageUrl?: string,
				senders: SubscriptionInvoiceEmailSenders,
				fromEmail: SubscriptionInvoiceEmailFromEmail,
				events: SubscriptionInvoiceEmailEventType[],
			}
		): Promise<CreateSubscriptionInvoiceEmailTemplateResponse> => {
			const {
				storeId,
				name,
				logoImageUrl,
				senders,
				fromEmail,
				events,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				name,
				logoImageUrl,
				senders,
				fromEmail,
				events,
			})
			const response = await fetch(
				new URL("/invoice-email-templates", baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
					body: requestBody,
				},
			)
			if (!response.ok) {
				throw new CreateSubscriptionInvoiceEmailTemplateError(await response.json())
			}
			return response.json()
		},
		getSubscriptionInvoiceEmailTemplate: async (
			options: {
				invoiceEmailTemplateId: string,
				storeId?: string,
			}
		): Promise<GetSubscriptionInvoiceEmailTemplateResponse> => {
			const {
				invoiceEmailTemplateId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoice-email-templates/${encodePathParameter(invoiceEmailTemplateId)}?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionInvoiceEmailTemplateError(await response.json())
			}
			return response.json()
		},
		deleteSubscriptionInvoiceEmailTemplate: async (
			options: {
				invoiceEmailTemplateId: string,
				storeId?: string,
			}
		): Promise<DeleteSubscriptionInvoiceEmailTemplateResponse> => {
			const {
				invoiceEmailTemplateId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoice-email-templates/${encodePathParameter(invoiceEmailTemplateId)}?${query}`, baseUrl),
				{
					method: "DELETE",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new DeleteSubscriptionInvoiceEmailTemplateError(await response.json())
			}
			return response.json()
		},
		updateSubscriptionInvoiceEmailTemplate: async (
			options: {
				invoiceEmailTemplateId: string,
				storeId?: string,
				name?: string,
				logoImageUrl?: string,
				senders?: UpdateSubscriptionInvoiceEmailTemplateBodySenders,
				fromEmail?: SubscriptionInvoiceEmailFromEmail,
				events?: SubscriptionInvoiceEmailEventType[],
			}
		): Promise<UpdateSubscriptionInvoiceEmailTemplateResponse> => {
			const {
				invoiceEmailTemplateId,
				storeId,
				name,
				logoImageUrl,
				senders,
				fromEmail,
				events,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				name,
				logoImageUrl,
				senders,
				fromEmail,
				events,
			})
			const response = await fetch(
				new URL(`/invoice-email-templates/${encodePathParameter(invoiceEmailTemplateId)}`, baseUrl),
				{
					method: "PATCH",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
					body: requestBody,
				},
			)
			if (!response.ok) {
				throw new UpdateSubscriptionInvoiceEmailTemplateError(await response.json())
			}
			return response.json()
		},
		activateSubscriptionInvoiceEmailTemplate: async (
			options: {
				invoiceEmailTemplateId: string,
				storeId?: string,
			}
		): Promise<ActivateSubscriptionInvoiceEmailTemplateResponse> => {
			const {
				invoiceEmailTemplateId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoice-email-templates/${encodePathParameter(invoiceEmailTemplateId)}/activate?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new ActivateSubscriptionInvoiceEmailTemplateError(await response.json())
			}
			return response.json()
		},
		deactivateSubscriptionInvoiceEmailTemplate: async (
			options: {
				invoiceEmailTemplateId: string,
				storeId?: string,
			}
		): Promise<DeactivateSubscriptionInvoiceEmailTemplateResponse> => {
			const {
				invoiceEmailTemplateId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoice-email-templates/${encodePathParameter(invoiceEmailTemplateId)}/deactivate?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new DeactivateSubscriptionInvoiceEmailTemplateError(await response.json())
			}
			return response.json()
		},
	}
}
export type InvoiceEmailTemplateClient = {
	/**
	 * 인보이스 메일 템플릿 다건 조회
	 *
	 * 상점의 인보이스 메일 템플릿 리스트를 조회합니다.
	 *
	 * @throws {@link GetSubscriptionInvoiceEmailTemplatesError}
	 */
	getSubscriptionInvoiceEmailTemplates: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 페이지 정보 */
			page: PageInput,
		}
	) => Promise<GetSubscriptionInvoiceEmailTemplatesResponse>
	/**
	 * 인보이스 메일 템플릿 생성
	 *
	 * 인보이스 메일 템플릿을 생성합니다. 생성한 템플릿은 비활성 상태입니다.
	 *
	 * @throws {@link CreateSubscriptionInvoiceEmailTemplateError}
	 */
	createSubscriptionInvoiceEmailTemplate: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 템플릿 이름 */
			name: string,
			/**
			 * 로고 이미지 주소
			 *
			 * 메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다.
			 */
			logoImageUrl?: string,
			/** 발신자 정보 */
			senders: SubscriptionInvoiceEmailSenders,
			/** 발신 이메일 */
			fromEmail: SubscriptionInvoiceEmailFromEmail,
			/** 보낼 메일 유형 */
			events: SubscriptionInvoiceEmailEventType[],
		}
	) => Promise<CreateSubscriptionInvoiceEmailTemplateResponse>
	/**
	 * 인보이스 메일 템플릿 조회
	 *
	 * 주어진 아이디로 인보이스 메일 템플릿을 조회합니다.
	 *
	 * @throws {@link GetSubscriptionInvoiceEmailTemplateError}
	 */
	getSubscriptionInvoiceEmailTemplate: (
		options: {
			/** 인보이스 메일 템플릿 아이디 */
			invoiceEmailTemplateId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<GetSubscriptionInvoiceEmailTemplateResponse>
	/**
	 * 인보이스 메일 템플릿 삭제
	 *
	 * 인보이스 메일 템플릿을 삭제합니다. 활성 템플릿은 비활성화한 뒤 삭제할 수 있습니다.
	 *
	 * @throws {@link DeleteSubscriptionInvoiceEmailTemplateError}
	 */
	deleteSubscriptionInvoiceEmailTemplate: (
		options: {
			/** 인보이스 메일 템플릿 아이디 */
			invoiceEmailTemplateId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<DeleteSubscriptionInvoiceEmailTemplateResponse>
	/**
	 * 인보이스 메일 템플릿 수정
	 *
	 * 인보이스 메일 템플릿을 수정합니다. 입력하지 않은 필드는 기존 값을 유지합니다. 활성 템플릿의 발신 이메일을 우리 회사 이메일로 바꾸려면 상점에 인증된 발신 도메인이 있어야 합니다.
	 *
	 * @throws {@link UpdateSubscriptionInvoiceEmailTemplateError}
	 */
	updateSubscriptionInvoiceEmailTemplate: (
		options: {
			/** 인보이스 메일 템플릿 아이디 */
			invoiceEmailTemplateId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 템플릿 이름 */
			name?: string,
			/**
			 * 로고 이미지 주소
			 *
			 * 메일 상단에 표시할 로고 이미지 주소입니다. 인증 없이 열리는 https 주소를 입력해 주세요. 가로 100px, 세로 24px 영역에 비율을 유지해 표시됩니다. null을 보내면 지웁니다.
			 */
			logoImageUrl?: string,
			/** 발신자 정보 */
			senders?: UpdateSubscriptionInvoiceEmailTemplateBodySenders,
			/**
			 * 발신 이메일
			 *
			 * 입력한 값으로 교체합니다.
			 */
			fromEmail?: SubscriptionInvoiceEmailFromEmail,
			/**
			 * 보낼 메일 유형
			 *
			 * 입력한 값으로 전체를 교체합니다.
			 */
			events?: SubscriptionInvoiceEmailEventType[],
		}
	) => Promise<UpdateSubscriptionInvoiceEmailTemplateResponse>
	/**
	 * 인보이스 메일 템플릿 활성화
	 *
	 * 템플릿을 활성화합니다. 상점의 다른 활성 템플릿은 비활성화됩니다. 발신 이메일이 우리 회사 이메일인 템플릿은 상점에 인증된 발신 도메인이 있어야 활성화할 수 있습니다.
	 *
	 * @throws {@link ActivateSubscriptionInvoiceEmailTemplateError}
	 */
	activateSubscriptionInvoiceEmailTemplate: (
		options: {
			/** 인보이스 메일 템플릿 아이디 */
			invoiceEmailTemplateId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<ActivateSubscriptionInvoiceEmailTemplateResponse>
	/**
	 * 인보이스 메일 템플릿 비활성화
	 *
	 * 템플릿을 비활성화합니다. 활성 템플릿이 없으면 인보이스 메일을 보내지 않습니다.
	 *
	 * @throws {@link DeactivateSubscriptionInvoiceEmailTemplateError}
	 */
	deactivateSubscriptionInvoiceEmailTemplate: (
		options: {
			/** 인보이스 메일 템플릿 아이디 */
			invoiceEmailTemplateId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<DeactivateSubscriptionInvoiceEmailTemplateResponse>
}
export class GetSubscriptionInvoiceEmailTemplatesError extends InvoiceEmailTemplateError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionInvoiceEmailTemplatesError.prototype)
		this.name = "GetSubscriptionInvoiceEmailTemplatesError"
	}
}
export class CreateSubscriptionInvoiceEmailTemplateError extends InvoiceEmailTemplateError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateNameAlreadyExistsError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateNameAlreadyExistsError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreateSubscriptionInvoiceEmailTemplateError.prototype)
		this.name = "CreateSubscriptionInvoiceEmailTemplateError"
	}
}
export class GetSubscriptionInvoiceEmailTemplateError extends InvoiceEmailTemplateError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionInvoiceEmailTemplateError.prototype)
		this.name = "GetSubscriptionInvoiceEmailTemplateError"
	}
}
export class DeleteSubscriptionInvoiceEmailTemplateError extends InvoiceEmailTemplateError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateActiveError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateActiveError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, DeleteSubscriptionInvoiceEmailTemplateError.prototype)
		this.name = "DeleteSubscriptionInvoiceEmailTemplateError"
	}
}
export class UpdateSubscriptionInvoiceEmailTemplateError extends InvoiceEmailTemplateError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailSenderDomainNotVerifiedError | SubscriptionInvoiceEmailTemplateNameAlreadyExistsError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailSenderDomainNotVerifiedError | SubscriptionInvoiceEmailTemplateNameAlreadyExistsError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, UpdateSubscriptionInvoiceEmailTemplateError.prototype)
		this.name = "UpdateSubscriptionInvoiceEmailTemplateError"
	}
}
export class ActivateSubscriptionInvoiceEmailTemplateError extends InvoiceEmailTemplateError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailSenderDomainNotVerifiedError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailSenderDomainNotVerifiedError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, ActivateSubscriptionInvoiceEmailTemplateError.prototype)
		this.name = "ActivateSubscriptionInvoiceEmailTemplateError"
	}
}
export class DeactivateSubscriptionInvoiceEmailTemplateError extends InvoiceEmailTemplateError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceEmailTemplateNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, DeactivateSubscriptionInvoiceEmailTemplateError.prototype)
		this.name = "DeactivateSubscriptionInvoiceEmailTemplateError"
	}
}
