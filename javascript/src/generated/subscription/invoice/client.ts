import { InvoiceError } from "./InvoiceError"
import type { Unrecognized } from "./../../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../../client"
import type { CancelSubscriptionInvoiceResponse } from "../../../generated/subscription/invoice/CancelSubscriptionInvoiceResponse"
import type { CreateSubscriptionInvoiceResponse } from "../../../generated/subscription/invoice/CreateSubscriptionInvoiceResponse"
import type { ForbiddenError } from "../../../generated/common/ForbiddenError"
import type { GetSubscriptionInvoiceResponse } from "../../../generated/subscription/invoice/GetSubscriptionInvoiceResponse"
import type { GetSubscriptionInvoiceStatsResponse } from "../../../generated/subscription/invoice/GetSubscriptionInvoiceStatsResponse"
import type { GetSubscriptionInvoicesAllResponse } from "../../../generated/subscription/invoice/GetSubscriptionInvoicesAllResponse"
import type { InvalidRequestError } from "../../../generated/common/InvalidRequestError"
import type { PageInput } from "../../../generated/common/PageInput"
import type { RegenerateSubscriptionInvoiceResponse } from "../../../generated/subscription/invoice/RegenerateSubscriptionInvoiceResponse"
import type { RetrySubscriptionInvoiceResponse } from "../../../generated/subscription/invoice/RetrySubscriptionInvoiceResponse"
import type { SettleSubscriptionInvoiceResponse } from "../../../generated/subscription/invoice/SettleSubscriptionInvoiceResponse"
import type { SortOrder } from "../../../generated/common/SortOrder"
import type { SubscriptionCustomerHasNoBillingKeyError } from "../../../generated/common/SubscriptionCustomerHasNoBillingKeyError"
import type { SubscriptionInvoiceAlreadyRegeneratedError } from "../../../generated/subscription/invoice/SubscriptionInvoiceAlreadyRegeneratedError"
import type { SubscriptionInvoiceFilterInput } from "../../../generated/subscription/invoice/SubscriptionInvoiceFilterInput"
import type { SubscriptionInvoiceItemForm } from "../../../generated/subscription/invoice/SubscriptionInvoiceItemForm"
import type { SubscriptionInvoiceNotFoundError } from "../../../generated/subscription/invoice/SubscriptionInvoiceNotFoundError"
import type { SubscriptionInvoiceSettlementMethod } from "../../../generated/common/SubscriptionInvoiceSettlementMethod"
import type { SubscriptionInvoiceSortBy } from "../../../generated/subscription/invoice/SubscriptionInvoiceSortBy"
import type { SubscriptionInvoiceStatus } from "../../../generated/common/SubscriptionInvoiceStatus"
import type { SubscriptionInvoiceStatusNotAllowedError } from "../../../generated/subscription/invoice/SubscriptionInvoiceStatusNotAllowedError"
import type { SubscriptionNotFoundError } from "../../../generated/common/SubscriptionNotFoundError"
import type { SubscriptionProductBillingPausedError } from "../../../generated/common/SubscriptionProductBillingPausedError"
import type { SubscriptionProductNotFoundError } from "../../../generated/common/SubscriptionProductNotFoundError"
import type { SubscriptionStatusNotAllowedError } from "../../../generated/common/SubscriptionStatusNotAllowedError"
import type { UnauthorizedError } from "../../../generated/common/UnauthorizedError"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function InvoiceClient(init: PortOneClientInit): InvoiceClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		getSubscriptionInvoicesAll: async (
			options: {
				storeId?: string,
				page: PageInput,
				statuses?: SubscriptionInvoiceStatus[],
				filter?: SubscriptionInvoiceFilterInput,
				sortBy?: SubscriptionInvoiceSortBy,
				sortOrder?: SortOrder,
			}
		): Promise<GetSubscriptionInvoicesAllResponse> => {
			const {
				storeId,
				page,
				statuses,
				filter,
				sortBy,
				sortOrder,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
				statuses,
				filter,
				sortBy,
				sortOrder,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoices?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionInvoicesAllError(await response.json())
			}
			return response.json()
		},
		createSubscriptionInvoice: async (
			options: {
				storeId?: string,
				subscriptionId: string,
				items: SubscriptionInvoiceItemForm[],
				memo?: string,
			}
		): Promise<CreateSubscriptionInvoiceResponse> => {
			const {
				storeId,
				subscriptionId,
				items,
				memo,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				subscriptionId,
				items,
				memo,
			})
			const response = await fetch(
				new URL("/invoices", baseUrl),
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
				throw new CreateSubscriptionInvoiceError(await response.json())
			}
			return response.json()
		},
		getSubscriptionInvoiceStats: async (
			options?: {
				storeId?: string,
				filter?: SubscriptionInvoiceFilterInput,
			}
		): Promise<GetSubscriptionInvoiceStatsResponse> => {
			const storeId = options?.storeId
			const filter = options?.filter
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				filter,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoices-stats?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionInvoiceStatsError(await response.json())
			}
			return response.json()
		},
		cancelSubscriptionInvoice: async (
			options: {
				invoiceId: string,
				storeId?: string,
			}
		): Promise<CancelSubscriptionInvoiceResponse> => {
			const {
				invoiceId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoices/${encodePathParameter(invoiceId)}/cancel?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new CancelSubscriptionInvoiceError(await response.json())
			}
			return response.json()
		},
		regenerateSubscriptionInvoice: async (
			options: {
				invoiceId: string,
				storeId?: string,
			}
		): Promise<RegenerateSubscriptionInvoiceResponse> => {
			const {
				invoiceId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoices/${encodePathParameter(invoiceId)}/regenerate?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new RegenerateSubscriptionInvoiceError(await response.json())
			}
			return response.json()
		},
		retrySubscriptionInvoice: async (
			options: {
				invoiceId: string,
				storeId?: string,
			}
		): Promise<RetrySubscriptionInvoiceResponse> => {
			const {
				invoiceId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoices/${encodePathParameter(invoiceId)}/retry?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new RetrySubscriptionInvoiceError(await response.json())
			}
			return response.json()
		},
		settleSubscriptionInvoice: async (
			options: {
				invoiceId: string,
				storeId?: string,
				method: SubscriptionInvoiceSettlementMethod,
				paidAt: string,
				depositorName?: string,
				memo?: string,
			}
		): Promise<SettleSubscriptionInvoiceResponse> => {
			const {
				invoiceId,
				storeId,
				method,
				paidAt,
				depositorName,
				memo,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				method,
				paidAt,
				depositorName,
				memo,
			})
			const response = await fetch(
				new URL(`/invoices/${encodePathParameter(invoiceId)}/settle`, baseUrl),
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
				throw new SettleSubscriptionInvoiceError(await response.json())
			}
			return response.json()
		},
		getSubscriptionInvoice: async (
			options: {
				invoiceId: string,
				storeId?: string,
			}
		): Promise<GetSubscriptionInvoiceResponse> => {
			const {
				invoiceId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/invoices/${encodePathParameter(invoiceId)}?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionInvoiceError(await response.json())
			}
			return response.json()
		},
	}
}
export type InvoiceClient = {
	/**
	 * 구독 인보이스 다건 조회
	 *
	 * 상점의 구독 인보이스를 조건에 맞춰 조회합니다. 기본은 생성 일시 역순입니다.
	 *
	 * @throws {@link GetSubscriptionInvoicesAllError}
	 */
	getSubscriptionInvoicesAll: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 페이지 정보 */
			page: PageInput,
			/**
			 * 인보이스 상태 리스트
			 *
			 * 미입력 시 모든 상태를 조회합니다.
			 */
			statuses?: SubscriptionInvoiceStatus[],
			/** 조회 조건 */
			filter?: SubscriptionInvoiceFilterInput,
			/**
			 * 정렬 기준
			 *
			 * 미입력 시 조회 기준 시점입니다.
			 */
			sortBy?: SubscriptionInvoiceSortBy,
			/**
			 * 정렬 방향
			 *
			 * 미입력 시 내림차순입니다.
			 */
			sortOrder?: SortOrder,
		}
	) => Promise<GetSubscriptionInvoicesAllResponse>
	/**
	 * 구독 인보이스 수동 청구
	 *
	 * 정기 청구와 별개로 인보이스를 만들어 즉시 결제합니다. 결제 결과는 반환된 인보이스의 상태로 확인합니다.
	 *
	 * @throws {@link CreateSubscriptionInvoiceError}
	 */
	createSubscriptionInvoice: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 구독 아이디 */
			subscriptionId: string,
			/**
			 * 청구 항목
			 *
			 * 등록된 상품이나 임의 항목을 담을 수 있습니다.
			 */
			items: SubscriptionInvoiceItemForm[],
			/** 메모 */
			memo?: string,
		}
	) => Promise<CreateSubscriptionInvoiceResponse>
	/**
	 * 구독 인보이스 집계 조회
	 *
	 * 목록과 같은 조건으로 인보이스의 상태별 건수와 통화별 금액을 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.
	 *
	 * @throws {@link GetSubscriptionInvoiceStatsError}
	 */
	getSubscriptionInvoiceStats: (
		options?: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 조회 조건 */
			filter?: SubscriptionInvoiceFilterInput,
		}
	) => Promise<GetSubscriptionInvoiceStatsResponse>
	/**
	 * 구독 인보이스 취소
	 *
	 * 청구를 취소합니다. 결제 실패 상태의 인보이스만 취소할 수 있습니다. 결제 대기·결제 완료·수동 완납·취소 상태에서는 취소할 수 없습니다.
	 *
	 * @throws {@link CancelSubscriptionInvoiceError}
	 */
	cancelSubscriptionInvoice: (
		options: {
			/** 인보이스 아이디 */
			invoiceId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<CancelSubscriptionInvoiceResponse>
	/**
	 * 구독 인보이스 재생성
	 *
	 * 취소한 정기 청구 회차를 지금 시점의 상품·할인으로 다시 계산해 새 인보이스로 만들고 결제합니다. 원래 인보이스는 취소된 채로 남습니다. 금액을 그대로 다시 결제하려면 결제 재시도를 사용합니다.
	 *
	 * @throws {@link RegenerateSubscriptionInvoiceError}
	 */
	regenerateSubscriptionInvoice: (
		options: {
			/** 인보이스 아이디 */
			invoiceId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<RegenerateSubscriptionInvoiceResponse>
	/**
	 * 구독 인보이스 결제 재시도
	 *
	 * 결제에 실패한 인보이스를 같은 금액으로 다시 결제합니다.
	 *
	 * @throws {@link RetrySubscriptionInvoiceError}
	 */
	retrySubscriptionInvoice: (
		options: {
			/** 인보이스 아이디 */
			invoiceId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<RetrySubscriptionInvoiceResponse>
	/**
	 * 구독 인보이스 수동 완납
	 *
	 * 계좌 입금 등으로 대금을 따로 받은 인보이스를 완납 처리합니다.
	 *
	 * @throws {@link SettleSubscriptionInvoiceError}
	 */
	settleSubscriptionInvoice: (
		options: {
			/** 인보이스 아이디 */
			invoiceId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 완납 방법 */
			method: SubscriptionInvoiceSettlementMethod,
			/**
			 * 입금 시각
			 *
			 * 실제로 돈을 받은 시각입니다. 지금보다 뒤일 수 없습니다.
			 * (RFC 3339 date-time)
			 */
			paidAt: string,
			/**
			 * 입금자명
			 *
			 * 1자 이상 256자 이하입니다.
			 */
			depositorName?: string,
			/**
			 * 메모
			 *
			 * 완납 처리한 경위를 남겨둘 수 있습니다.
			 */
			memo?: string,
		}
	) => Promise<SettleSubscriptionInvoiceResponse>
	/**
	 * 구독 인보이스 조회
	 *
	 * 주어진 아이디로 구독 인보이스를 조회합니다.
	 *
	 * @throws {@link GetSubscriptionInvoiceError}
	 */
	getSubscriptionInvoice: (
		options: {
			/** 인보이스 아이디 */
			invoiceId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<GetSubscriptionInvoiceResponse>
}
export class GetSubscriptionInvoicesAllError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionInvoicesAllError.prototype)
		this.name = "GetSubscriptionInvoicesAllError"
	}
}
export class CreateSubscriptionInvoiceError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionNotFoundError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionNotFoundError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreateSubscriptionInvoiceError.prototype)
		this.name = "CreateSubscriptionInvoiceError"
	}
}
export class GetSubscriptionInvoiceStatsError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionInvoiceStatsError.prototype)
		this.name = "GetSubscriptionInvoiceStatsError"
	}
}
export class CancelSubscriptionInvoiceError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CancelSubscriptionInvoiceError.prototype)
		this.name = "CancelSubscriptionInvoiceError"
	}
}
export class RegenerateSubscriptionInvoiceError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionInvoiceAlreadyRegeneratedError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionInvoiceAlreadyRegeneratedError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, RegenerateSubscriptionInvoiceError.prototype)
		this.name = "RegenerateSubscriptionInvoiceError"
	}
}
export class RetrySubscriptionInvoiceError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, RetrySubscriptionInvoiceError.prototype)
		this.name = "RetrySubscriptionInvoiceError"
	}
}
export class SettleSubscriptionInvoiceError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceNotFoundError | SubscriptionInvoiceStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, SettleSubscriptionInvoiceError.prototype)
		this.name = "SettleSubscriptionInvoiceError"
	}
}
export class GetSubscriptionInvoiceError extends InvoiceError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionInvoiceNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionInvoiceError.prototype)
		this.name = "GetSubscriptionInvoiceError"
	}
}
