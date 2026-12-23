import { SubscriptionError } from "./SubscriptionError"
import type { Unrecognized } from "./../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../client"
import { CustomerClient } from "./customer/client"
import { DiscountClient } from "./discount/client"
import { InvoiceEmailTemplateClient } from "./invoiceEmailTemplate/client"
import { InvoiceClient } from "./invoice/client"
import { ProductClient } from "./product/client"
import type { AddSubscriptionDiscountResponse } from "../../generated/subscription/AddSubscriptionDiscountResponse"
import type { CancelSubscriptionResponse } from "../../generated/subscription/CancelSubscriptionResponse"
import type { ChargeTestSubscriptionResponse } from "../../generated/subscription/ChargeTestSubscriptionResponse"
import type { CreateSubscriptionResponse } from "../../generated/subscription/CreateSubscriptionResponse"
import type { ForbiddenError } from "../../generated/common/ForbiddenError"
import type { GetSubscriptionDiscountUsagesResponse } from "../../generated/subscription/GetSubscriptionDiscountUsagesResponse"
import type { GetSubscriptionInvoicesResponse } from "../../generated/subscription/GetSubscriptionInvoicesResponse"
import type { GetSubscriptionResponse } from "../../generated/subscription/GetSubscriptionResponse"
import type { GetSubscriptionStatsResponse } from "../../generated/subscription/GetSubscriptionStatsResponse"
import type { GetSubscriptionsResponse } from "../../generated/subscription/GetSubscriptionsResponse"
import type { InvalidRequestError } from "../../generated/common/InvalidRequestError"
import type { Map_String } from "../../generated/common/Map_String"
import type { PageInput } from "../../generated/common/PageInput"
import type { PauseSubscriptionResponse } from "../../generated/subscription/PauseSubscriptionResponse"
import type { PreRegisterSubscriptionResponse } from "../../generated/subscription/PreRegisterSubscriptionResponse"
import type { PreviewSubscriptionInvoiceResponse } from "../../generated/subscription/PreviewSubscriptionInvoiceResponse"
import type { RemoveSubscriptionDiscountResponse } from "../../generated/subscription/RemoveSubscriptionDiscountResponse"
import type { ResumeSubscriptionResponse } from "../../generated/subscription/ResumeSubscriptionResponse"
import type { SortOrder } from "../../generated/common/SortOrder"
import type { SubscriptionAlreadyExistsError } from "../../generated/common/SubscriptionAlreadyExistsError"
import type { SubscriptionCurrencyMismatchError } from "../../generated/common/SubscriptionCurrencyMismatchError"
import type { SubscriptionCustomerEmailRequiredError } from "../../generated/common/SubscriptionCustomerEmailRequiredError"
import type { SubscriptionCustomerHasNoBillingKeyError } from "../../generated/common/SubscriptionCustomerHasNoBillingKeyError"
import type { SubscriptionCustomerNotFoundError } from "../../generated/common/SubscriptionCustomerNotFoundError"
import type { SubscriptionCustomerNotInTestModeError } from "../../generated/subscription/SubscriptionCustomerNotInTestModeError"
import type { SubscriptionDiscountAlreadyAppliedError } from "../../generated/common/SubscriptionDiscountAlreadyAppliedError"
import type { SubscriptionDiscountApplication } from "../../generated/common/SubscriptionDiscountApplication"
import type { SubscriptionDiscountAppliesTo } from "../../generated/common/SubscriptionDiscountAppliesTo"
import type { SubscriptionDiscountArchivedError } from "../../generated/common/SubscriptionDiscountArchivedError"
import type { SubscriptionDiscountCurrencyMismatchError } from "../../generated/common/SubscriptionDiscountCurrencyMismatchError"
import type { SubscriptionDiscountDuration } from "../../generated/common/SubscriptionDiscountDuration"
import type { SubscriptionDiscountNotFoundError } from "../../generated/common/SubscriptionDiscountNotFoundError"
import type { SubscriptionDiscountProductsNotInSubscriptionError } from "../../generated/common/SubscriptionDiscountProductsNotInSubscriptionError"
import type { SubscriptionDiscountRedeemByPassedError } from "../../generated/common/SubscriptionDiscountRedeemByPassedError"
import type { SubscriptionIntervalMismatchError } from "../../generated/common/SubscriptionIntervalMismatchError"
import type { SubscriptionIntervalUnit } from "../../generated/common/SubscriptionIntervalUnit"
import type { SubscriptionInvoiceEmailLocale } from "../../generated/common/SubscriptionInvoiceEmailLocale"
import type { SubscriptionItem } from "../../generated/common/SubscriptionItem"
import type { SubscriptionLatestInvoiceStatusFilter } from "../../generated/subscription/SubscriptionLatestInvoiceStatusFilter"
import type { SubscriptionNotFoundError } from "../../generated/common/SubscriptionNotFoundError"
import type { SubscriptionOneTimeProductNotAddableError } from "../../generated/subscription/SubscriptionOneTimeProductNotAddableError"
import type { SubscriptionPaymentOptions } from "../../generated/common/SubscriptionPaymentOptions"
import type { SubscriptionPreRegisterCustomerInput } from "../../generated/subscription/SubscriptionPreRegisterCustomerInput"
import type { SubscriptionProductArchivedError } from "../../generated/common/SubscriptionProductArchivedError"
import type { SubscriptionProductBillingPausedError } from "../../generated/common/SubscriptionProductBillingPausedError"
import type { SubscriptionProductNotFoundError } from "../../generated/common/SubscriptionProductNotFoundError"
import type { SubscriptionSortBy } from "../../generated/subscription/SubscriptionSortBy"
import type { SubscriptionStatus } from "../../generated/common/SubscriptionStatus"
import type { SubscriptionStatusNotAllowedError } from "../../generated/common/SubscriptionStatusNotAllowedError"
import type { UnauthorizedError } from "../../generated/common/UnauthorizedError"
import type { UpdateSubscriptionBodyPaymentOptions } from "../../generated/subscription/UpdateSubscriptionBodyPaymentOptions"
import type { UpdateSubscriptionResponse } from "../../generated/subscription/UpdateSubscriptionResponse"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function SubscriptionClient(init: PortOneClientInit): SubscriptionClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		getSubscriptions: async (
			options: {
				storeId?: string,
				page: PageInput,
				status?: SubscriptionStatus,
				customerId?: string,
				metadata?: Map_String,
				statuses?: SubscriptionStatus[],
				intervalUnits?: SubscriptionIntervalUnit[],
				latestInvoiceStatuses?: SubscriptionLatestInvoiceStatusFilter[],
				sortBy?: SubscriptionSortBy,
				sortOrder?: SortOrder,
			}
		): Promise<GetSubscriptionsResponse> => {
			const {
				storeId,
				page,
				status,
				customerId,
				metadata,
				statuses,
				intervalUnits,
				latestInvoiceStatuses,
				sortBy,
				sortOrder,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
				status,
				customerId,
				metadata,
				statuses,
				intervalUnits,
				latestInvoiceStatuses,
				sortBy,
				sortOrder,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionsError(await response.json())
			}
			return response.json()
		},
		createSubscription: async (
			options: {
				storeId?: string,
				id?: string,
				customerId: string,
				items: SubscriptionItem[],
				discounts?: SubscriptionDiscountApplication[],
				billStartDate?: string,
				endDate?: string,
				sendInvoiceEmail?: boolean,
				metadata?: Map_String,
				paymentOptions?: SubscriptionPaymentOptions,
				memo?: string,
				invoiceEmailLocale?: SubscriptionInvoiceEmailLocale,
			}
		): Promise<CreateSubscriptionResponse> => {
			const {
				storeId,
				id,
				customerId,
				items,
				discounts,
				billStartDate,
				endDate,
				sendInvoiceEmail,
				metadata,
				paymentOptions,
				memo,
				invoiceEmailLocale,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				id,
				customerId,
				items,
				discounts,
				billStartDate,
				endDate,
				sendInvoiceEmail,
				metadata,
				paymentOptions,
				memo,
				invoiceEmailLocale,
			})
			const response = await fetch(
				new URL("/subscriptions", baseUrl),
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
				throw new CreateSubscriptionError(await response.json())
			}
			return response.json()
		},
		getSubscriptionStats: async (
			options?: {
				storeId?: string,
				customerId?: string,
				metadata?: Map_String,
				intervalUnits?: SubscriptionIntervalUnit[],
				latestInvoiceStatuses?: SubscriptionLatestInvoiceStatusFilter[],
			}
		): Promise<GetSubscriptionStatsResponse> => {
			const storeId = options?.storeId
			const customerId = options?.customerId
			const metadata = options?.metadata
			const intervalUnits = options?.intervalUnits
			const latestInvoiceStatuses = options?.latestInvoiceStatuses
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				customerId,
				metadata,
				intervalUnits,
				latestInvoiceStatuses,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions-stats?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionStatsError(await response.json())
			}
			return response.json()
		},
		preRegisterSubscription: async (
			options: {
				storeId?: string,
				id?: string,
				customer: SubscriptionPreRegisterCustomerInput,
				items: SubscriptionItem[],
				discounts?: SubscriptionDiscountApplication[],
				endDate?: string,
				sendInvoiceEmail?: boolean,
				metadata?: Map_String,
				paymentOptions?: SubscriptionPaymentOptions,
				memo?: string,
				invoiceEmailLocale?: SubscriptionInvoiceEmailLocale,
			}
		): Promise<PreRegisterSubscriptionResponse> => {
			const {
				storeId,
				id,
				customer,
				items,
				discounts,
				endDate,
				sendInvoiceEmail,
				metadata,
				paymentOptions,
				memo,
				invoiceEmailLocale,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				id,
				customer,
				items,
				discounts,
				endDate,
				sendInvoiceEmail,
				metadata,
				paymentOptions,
				memo,
				invoiceEmailLocale,
			})
			const response = await fetch(
				new URL("/subscriptions/pre-register", baseUrl),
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
				throw new PreRegisterSubscriptionError(await response.json())
			}
			return response.json()
		},
		getSubscription: async (
			options: {
				subscriptionId: string,
				storeId?: string,
			}
		): Promise<GetSubscriptionResponse> => {
			const {
				subscriptionId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionError(await response.json())
			}
			return response.json()
		},
		updateSubscription: async (
			options: {
				subscriptionId: string,
				storeId?: string,
				items?: SubscriptionItem[],
				endDate?: string,
				sendInvoiceEmail?: boolean,
				nextBillingDate?: string,
				metadata?: Map_String,
				paymentOptions?: UpdateSubscriptionBodyPaymentOptions,
				memo?: string,
				invoiceEmailLocale?: SubscriptionInvoiceEmailLocale,
			}
		): Promise<UpdateSubscriptionResponse> => {
			const {
				subscriptionId,
				storeId,
				items,
				endDate,
				sendInvoiceEmail,
				nextBillingDate,
				metadata,
				paymentOptions,
				memo,
				invoiceEmailLocale,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				items,
				endDate,
				sendInvoiceEmail,
				nextBillingDate,
				metadata,
				paymentOptions,
				memo,
				invoiceEmailLocale,
			})
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}`, baseUrl),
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
				throw new UpdateSubscriptionError(await response.json())
			}
			return response.json()
		},
		cancelSubscription: async (
			options: {
				subscriptionId: string,
				storeId?: string,
			}
		): Promise<CancelSubscriptionResponse> => {
			const {
				subscriptionId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/cancel?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new CancelSubscriptionError(await response.json())
			}
			return response.json()
		},
		chargeTestSubscription: async (
			options: {
				subscriptionId: string,
				storeId?: string,
				simulateFailure?: boolean,
			}
		): Promise<ChargeTestSubscriptionResponse> => {
			const {
				subscriptionId,
				storeId,
				simulateFailure,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				simulateFailure,
			})
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/charge-test`, baseUrl),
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
				throw new ChargeTestSubscriptionError(await response.json())
			}
			return response.json()
		},
		getSubscriptionDiscountUsages: async (
			options: {
				subscriptionId: string,
				storeId?: string,
			}
		): Promise<GetSubscriptionDiscountUsagesResponse> => {
			const {
				subscriptionId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/discounts?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionDiscountUsagesError(await response.json())
			}
			return response.json()
		},
		addSubscriptionDiscount: async (
			options: {
				subscriptionId: string,
				storeId?: string,
				discountId: string,
				appliesTo: SubscriptionDiscountAppliesTo,
				duration: SubscriptionDiscountDuration,
			}
		): Promise<AddSubscriptionDiscountResponse> => {
			const {
				subscriptionId,
				storeId,
				discountId,
				appliesTo,
				duration,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				discountId,
				appliesTo,
				duration,
			})
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/discounts`, baseUrl),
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
				throw new AddSubscriptionDiscountError(await response.json())
			}
			return response.json()
		},
		removeSubscriptionDiscount: async (
			options: {
				subscriptionId: string,
				discountId: string,
				storeId?: string,
				appliesTo?: SubscriptionDiscountAppliesTo,
			}
		): Promise<RemoveSubscriptionDiscountResponse> => {
			const {
				subscriptionId,
				discountId,
				storeId,
				appliesTo,
			} = options
			const requestBody = JSON.stringify({
				appliesTo,
			})
			const query = [
				["storeId", storeId ?? init.storeId],
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/discounts/${encodePathParameter(discountId)}?${query}`, baseUrl),
				{
					method: "DELETE",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new RemoveSubscriptionDiscountError(await response.json())
			}
			return response.json()
		},
		previewSubscriptionInvoice: async (
			options: {
				subscriptionId: string,
				storeId?: string,
			}
		): Promise<PreviewSubscriptionInvoiceResponse> => {
			const {
				subscriptionId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/invoice-preview?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new PreviewSubscriptionInvoiceError(await response.json())
			}
			return response.json()
		},
		getSubscriptionInvoices: async (
			options: {
				subscriptionId: string,
				storeId?: string,
				page: PageInput,
				from?: string,
				to?: string,
			}
		): Promise<GetSubscriptionInvoicesResponse> => {
			const {
				subscriptionId,
				storeId,
				page,
				from,
				to,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
				from,
				to,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/invoices?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionInvoicesError(await response.json())
			}
			return response.json()
		},
		pauseSubscription: async (
			options: {
				subscriptionId: string,
				storeId?: string,
			}
		): Promise<PauseSubscriptionResponse> => {
			const {
				subscriptionId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/pause?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new PauseSubscriptionError(await response.json())
			}
			return response.json()
		},
		resumeSubscription: async (
			options: {
				subscriptionId: string,
				storeId?: string,
			}
		): Promise<ResumeSubscriptionResponse> => {
			const {
				subscriptionId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/subscriptions/${encodePathParameter(subscriptionId)}/resume?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new ResumeSubscriptionError(await response.json())
			}
			return response.json()
		},
		customer: CustomerClient(init),
		discount: DiscountClient(init),
		invoiceEmailTemplate: InvoiceEmailTemplateClient(init),
		invoice: InvoiceClient(init),
		product: ProductClient(init),
	}
}
export type SubscriptionClient = {
	/**
	 * 구독 다건 조회
	 *
	 * 조건에 맞는 구독 리스트를 조회합니다.
	 *
	 * @throws {@link GetSubscriptionsError}
	 */
	getSubscriptions: (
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
			 * 구독 상태
			 *
			 * 구독 상태 리스트와 함께 입력할 수 없습니다.
			 */
			status?: SubscriptionStatus,
			/** 고객 아이디 */
			customerId?: string,
			/**
			 * 사용자 정의 데이터
			 *
			 * 입력한 key-value가 모두 일치하는 구독만 조회합니다.
			 */
			metadata?: Map_String,
			/**
			 * 구독 상태 리스트
			 *
			 * 미입력 시 모든 상태를 조회합니다. 구독 상태와 함께 입력할 수 없습니다.
			 */
			statuses?: SubscriptionStatus[],
			/**
			 * 청구 주기 단위 리스트
			 *
			 * 미입력 시 모든 청구 주기를 조회합니다. 청구 주기가 없는 구독은 이 조건을 입력하면 조회되지 않습니다.
			 */
			intervalUnits?: SubscriptionIntervalUnit[],
			/**
			 * 마지막 인보이스 상태 리스트
			 *
			 * 미입력 시 마지막 인보이스 상태와 관계없이 조회합니다.
			 */
			latestInvoiceStatuses?: SubscriptionLatestInvoiceStatusFilter[],
			/**
			 * 정렬 기준
			 *
			 * 미입력 시 생성 일시입니다. 값이 없는 구독은 정렬 방향과 관계없이 맨 뒤에 오고, 값이 같은 구독은 생성 일시 내림차순으로 정렬합니다.
			 */
			sortBy?: SubscriptionSortBy,
			/**
			 * 정렬 방향
			 *
			 * 미입력 시 내림차순입니다.
			 */
			sortOrder?: SortOrder,
		}
	) => Promise<GetSubscriptionsResponse>
	/**
	 * 구독 생성
	 *
	 * 이미 등록된 고객에게 구독을 추가합니다. 청구 시작일이 오늘이면 첫 인보이스를 즉시 결제합니다.
	 *
	 * @throws {@link CreateSubscriptionError}
	 */
	createSubscription: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 구독 아이디
			 *
			 * 미입력 시 자동 생성됩니다.
			 */
			id?: string,
			/** 고객 아이디 */
			customerId: string,
			/**
			 * 구독 항목
			 *
			 * 정기 과금 상품이 하나 이상 있어야 합니다.
			 */
			items: SubscriptionItem[],
			/**
			 * 붙일 할인
			 *
			 * 할인마다 적용 범위와 지속 방식을 정합니다.
			 */
			discounts?: SubscriptionDiscountApplication[],
			/**
			 * 청구 시작일
			 *
			 * 미입력 시 오늘입니다. 지난 날짜는 입력할 수 없습니다.
			 * (yyyy-MM-dd)
			 */
			billStartDate?: string,
			/**
			 * 구독 종료일
			 *
			 * 구독이 끝나는 날로, 청구 시작일보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. 미입력 시 무기한입니다.
			 * (yyyy-MM-dd)
			 */
			endDate?: string,
			/**
			 * 인보이스 메일 발송 여부
			 *
			 * 미입력 시 고객 이메일이 있으면 발송합니다.
			 */
			sendInvoiceEmail?: boolean,
			/** 사용자 정의 데이터 */
			metadata?: Map_String,
			/**
			 * 결제 옵션
			 *
			 * 매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
			 */
			paymentOptions?: SubscriptionPaymentOptions,
			/**
			 * 메모
			 *
			 * 고객사 내부 메모입니다.
			 */
			memo?: string,
			/**
			 * 인보이스 메일 언어
			 *
			 * 결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.
			 */
			invoiceEmailLocale?: SubscriptionInvoiceEmailLocale,
		}
	) => Promise<CreateSubscriptionResponse>
	/**
	 * 구독 집계 조회
	 *
	 * 목록과 같은 조건으로 구독의 상태별 건수를 집계합니다. 상태별로 세므로 상태 조건은 받지 않습니다.
	 *
	 * @throws {@link GetSubscriptionStatsError}
	 */
	getSubscriptionStats: (
		options?: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 고객 아이디 */
			customerId?: string,
			/**
			 * 사용자 정의 데이터
			 *
			 * 입력한 key-value가 모두 일치하는 구독만 셉니다.
			 */
			metadata?: Map_String,
			/**
			 * 청구 주기 단위 리스트
			 *
			 * 미입력 시 모든 청구 주기를 셉니다. 청구 주기가 없는 구독은 이 조건을 입력하면 세지 않습니다.
			 */
			intervalUnits?: SubscriptionIntervalUnit[],
			/**
			 * 마지막 인보이스 상태 리스트
			 *
			 * 미입력 시 마지막 인보이스 상태와 관계없이 셉니다.
			 */
			latestInvoiceStatuses?: SubscriptionLatestInvoiceStatusFilter[],
		}
	) => Promise<GetSubscriptionStatsResponse>
	/**
	 * 구독 사전 등록
	 *
	 * 결제수단 없이 구독을 미리 만듭니다. 구독 등록 SDK로 결제수단이 등록되면 그 시점에 구독이 시작되고 첫 회차를 결제합니다. 그 전까지 구독은 INCOMPLETE 상태이며 시작일이 없습니다. 고객이 없으면 함께 만들고, 있으면 입력한 필드만 갱신합니다.
	 *
	 * @throws {@link PreRegisterSubscriptionError}
	 */
	preRegisterSubscription: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 구독 아이디
			 *
			 * 미입력 시 자동 생성됩니다.
			 */
			id?: string,
			/** 구독 고객 */
			customer: SubscriptionPreRegisterCustomerInput,
			/**
			 * 구독 항목
			 *
			 * 정기 과금 상품이 하나 이상 있어야 합니다.
			 */
			items: SubscriptionItem[],
			/**
			 * 붙일 할인
			 *
			 * 할인마다 적용 범위와 지속 방식을 정합니다.
			 */
			discounts?: SubscriptionDiscountApplication[],
			/**
			 * 구독 종료일
			 *
			 * 구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날이 되면 구독 등록을 할 수 없습니다. 미입력 시 무기한입니다.
			 * (yyyy-MM-dd)
			 */
			endDate?: string,
			/**
			 * 인보이스 메일 발송 여부
			 *
			 * 미입력 시 고객 이메일이 있으면 발송합니다.
			 */
			sendInvoiceEmail?: boolean,
			/** 사용자 정의 데이터 */
			metadata?: Map_String,
			/**
			 * 결제 옵션
			 *
			 * 매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
			 */
			paymentOptions?: SubscriptionPaymentOptions,
			/**
			 * 메모
			 *
			 * 고객사 내부 메모입니다.
			 */
			memo?: string,
			/**
			 * 인보이스 메일 언어
			 *
			 * 결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.
			 */
			invoiceEmailLocale?: SubscriptionInvoiceEmailLocale,
		}
	) => Promise<PreRegisterSubscriptionResponse>
	/**
	 * 구독 조회
	 *
	 * 주어진 아이디로 구독을 조회합니다. 붙어 있는 할인과 다음 청구 예정 시각이 함께 내려갑니다.
	 *
	 * @throws {@link GetSubscriptionError}
	 */
	getSubscription: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<GetSubscriptionResponse>
	/**
	 * 구독 수정
	 *
	 * 구독을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 변경은 다음 결제부터 반영됩니다. 일할 계산은 하지 않습니다.
	 *
	 * @throws {@link UpdateSubscriptionError}
	 */
	updateSubscription: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 구독 항목
			 *
			 * 전체 교체입니다. 추가·삭제·수량 변경을 한 번에 보냅니다. 정기 과금 상품이 하나 이상 있어야 하고, 담긴 정기 상품들의 청구 주기와 담긴 상품들의 통화가 같아야 합니다. 시작한 구독은 청구 주기나 통화가 다른 상품으로 바꿀 수 없고, 사전 등록 상태(구독 등록 전)에서는 새 상품의 청구 주기와 통화를 따릅니다. 통화가 바뀔 때 통화가 다른 정액 할인이 붙어 있으면 바꿀 수 없으니 할인을 먼저 떼어야 합니다. 일회성 상품은 첫 회차에만 청구되므로, 첫 회차를 청구한 뒤에는 일회성 상품을 새로 담을 수 없습니다.
			 */
			items?: SubscriptionItem[],
			/**
			 * 구독 종료일
			 *
			 * 구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. null을 보내면 무기한이 됩니다.
			 * (yyyy-MM-dd)
			 */
			endDate?: string,
			/**
			 * 인보이스 메일 발송 여부
			 *
			 * null을 보내도 무시됩니다.
			 */
			sendInvoiceEmail?: boolean,
			/**
			 * 다음 청구일
			 *
			 * 정기결제일을 옮깁니다. 오늘보다 뒤이고 종료일보다 앞이어야 하며, 지정한 날짜가 새 청구 기준일이 됩니다. 기준 시각과 회차 번호는 유지됩니다. 사전 등록한 구독은 구독 등록 전에 지정할 수 없습니다. null을 보내도 무시됩니다.
			 * (yyyy-MM-dd)
			 */
			nextBillingDate?: string,
			/**
			 * 사용자 정의 데이터
			 *
			 * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
			 */
			metadata?: Map_String,
			/**
			 * 결제 옵션
			 *
			 * 입력한 필드만 고치고, null을 보낸 필드는 지웁니다. 다음 결제와 실패한 인보이스의 재시도부터 반영됩니다. 고객에게 등록된 결제수단이 있으면 고친 값으로 결제할 수 있는지 미리 확인하고, 결제할 수 없으면 수정하지 않습니다. 결제 옵션 자체에 null을 보내면 무시됩니다.
			 */
			paymentOptions?: UpdateSubscriptionBodyPaymentOptions,
			/**
			 * 메모
			 *
			 * 고객사 내부 메모입니다. null을 보내면 지웁니다.
			 */
			memo?: string,
			/**
			 * 인보이스 메일 언어
			 *
			 * 다음에 보내는 결제 결과 메일부터 반영됩니다. null을 보내면 지우고, 이후 메일은 한국어로 보냅니다.
			 */
			invoiceEmailLocale?: SubscriptionInvoiceEmailLocale,
		}
	) => Promise<UpdateSubscriptionResponse>
	/**
	 * 구독 해지
	 *
	 * 구독을 해지합니다. 해지한 구독은 다시 살릴 수 없습니다.
	 *
	 * @throws {@link CancelSubscriptionError}
	 */
	cancelSubscription: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<CancelSubscriptionResponse>
	/**
	 * 테스트 구독 즉시 청구
	 *
	 * 테스트 고객의 구독을 지금 한 회차 청구합니다. 다음 청구 예정 회차를 앞당겨 청구하며, 결제 실패를 시험하려면 실패 시뮬레이션을 켭니다.
	 *
	 * @throws {@link ChargeTestSubscriptionError}
	 */
	chargeTestSubscription: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 실패 시뮬레이션 여부
			 *
			 * true면 결제사에 요청하지 않고 결제 실패로 처리합니다. 실패 웹훅과 미완료 상태를 시험할 때 씁니다.
			 */
			simulateFailure?: boolean,
		}
	) => Promise<ChargeTestSubscriptionResponse>
	/**
	 * 구독에 붙은 할인 조회
	 *
	 * 구독에 붙어 있는 할인을 남은 회차와 상태와 함께 조회합니다. 제거된 할인은 빠집니다.
	 *
	 * @throws {@link GetSubscriptionDiscountUsagesError}
	 */
	getSubscriptionDiscountUsages: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<GetSubscriptionDiscountUsagesResponse>
	/**
	 * 구독에 할인 추가
	 *
	 * 구독에 할인을 붙입니다. 다음 결제부터 적용되며 결제 직전까지 추가할 수 있습니다. 개수 제한은 없고 같은 할인을 중복해서 붙일 수는 없습니다.
	 *
	 * @throws {@link AddSubscriptionDiscountError}
	 */
	addSubscriptionDiscount: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 붙일 할인 아이디 */
			discountId: string,
			/**
			 * 적용 범위
			 *
			 * 같은 할인을 상품 범위로 여러 번 붙일 수 있으나 상품이 겹치면 안 되고, 구독 전체 범위는 하나만 둘 수 있습니다.
			 */
			appliesTo: SubscriptionDiscountAppliesTo,
			/** 지속 방식 */
			duration: SubscriptionDiscountDuration,
		}
	) => Promise<AddSubscriptionDiscountResponse>
	/**
	 * 구독에서 할인 제거
	 *
	 * 구독에서 할인을 제거합니다. 적용 범위를 지정하면 그 범위로 붙은 것만, 지정하지 않으면 그 할인이 붙은 모든 범위를 제거합니다. 다음 결제부터 그 할인이 적용되지 않습니다. 붙어 있지 않으면 아무 일도 하지 않습니다.
	 *
	 * @throws {@link RemoveSubscriptionDiscountError}
	 */
	removeSubscriptionDiscount: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/** 제거할 할인 아이디 */
			discountId: string,
			/** 상점 아이디 */
			storeId?: string,
			/**
			 * 제거할 적용 범위
			 *
			 * 미입력 시 그 할인이 붙은 모든 범위를 제거합니다.
			 */
			appliesTo?: SubscriptionDiscountAppliesTo,
		}
	) => Promise<RemoveSubscriptionDiscountResponse>
	/**
	 * 다음 인보이스 미리보기
	 *
	 * 구독의 다음 회차가 어떻게 청구될지 미리 계산해 보여줍니다. 실제 인보이스를 만들지는 않습니다.
	 *
	 * @throws {@link PreviewSubscriptionInvoiceError}
	 */
	previewSubscriptionInvoice: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<PreviewSubscriptionInvoiceResponse>
	/**
	 * 구독의 인보이스 다건 조회
	 *
	 * 한 구독의 인보이스를 청구 일시 역순으로 조회합니다.
	 *
	 * @throws {@link GetSubscriptionInvoicesError}
	 */
	getSubscriptionInvoices: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 페이지 정보 */
			page: PageInput,
			/**
			 * 조회 시작 일시
			 *
			 * 청구 일시 기준입니다. 미입력 시 90일 전입니다.
			 * (RFC 3339 date-time)
			 */
			from?: string,
			/**
			 * 조회 종료 일시
			 *
			 * 청구 일시 기준입니다. 미입력 시 현재입니다.
			 * (RFC 3339 date-time)
			 */
			to?: string,
		}
	) => Promise<GetSubscriptionInvoicesResponse>
	/**
	 * 구독 일시중지
	 *
	 * 구독을 일시중지합니다. 중지 중에는 인보이스 생성과 결제가 없습니다.
	 *
	 * @throws {@link PauseSubscriptionError}
	 */
	pauseSubscription: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<PauseSubscriptionResponse>
	/**
	 * 구독 재개
	 *
	 * 일시중지한 구독을 재개합니다. 청구 기준일과 기준 시각을 유지하므로 원래 정기결제일에 다음 인보이스를 만듭니다.
	 *
	 * @throws {@link ResumeSubscriptionError}
	 */
	resumeSubscription: (
		options: {
			/** 구독 아이디 */
			subscriptionId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<ResumeSubscriptionResponse>
	customer: CustomerClient
	discount: DiscountClient
	invoiceEmailTemplate: InvoiceEmailTemplateClient
	invoice: InvoiceClient
	product: ProductClient
}
export class GetSubscriptionsError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionsError.prototype)
		this.name = "GetSubscriptionsError"
	}
}
export class CreateSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionAlreadyExistsError | SubscriptionCurrencyMismatchError | SubscriptionCustomerEmailRequiredError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionCustomerNotFoundError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionIntervalMismatchError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionAlreadyExistsError | SubscriptionCurrencyMismatchError | SubscriptionCustomerEmailRequiredError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionCustomerNotFoundError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionIntervalMismatchError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreateSubscriptionError.prototype)
		this.name = "CreateSubscriptionError"
	}
}
export class GetSubscriptionStatsError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionStatsError.prototype)
		this.name = "GetSubscriptionStatsError"
	}
}
export class PreRegisterSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionAlreadyExistsError | SubscriptionCurrencyMismatchError | SubscriptionCustomerEmailRequiredError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionIntervalMismatchError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionAlreadyExistsError | SubscriptionCurrencyMismatchError | SubscriptionCustomerEmailRequiredError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionIntervalMismatchError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, PreRegisterSubscriptionError.prototype)
		this.name = "PreRegisterSubscriptionError"
	}
}
export class GetSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionError.prototype)
		this.name = "GetSubscriptionError"
	}
}
export class UpdateSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCurrencyMismatchError | SubscriptionCustomerEmailRequiredError | SubscriptionIntervalMismatchError | SubscriptionNotFoundError | SubscriptionOneTimeProductNotAddableError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCurrencyMismatchError | SubscriptionCustomerEmailRequiredError | SubscriptionIntervalMismatchError | SubscriptionNotFoundError | SubscriptionOneTimeProductNotAddableError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, UpdateSubscriptionError.prototype)
		this.name = "UpdateSubscriptionError"
	}
}
export class CancelSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CancelSubscriptionError.prototype)
		this.name = "CancelSubscriptionError"
	}
}
export class ChargeTestSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionCustomerNotInTestModeError | SubscriptionNotFoundError | SubscriptionProductBillingPausedError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionCustomerNotInTestModeError | SubscriptionNotFoundError | SubscriptionProductBillingPausedError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, ChargeTestSubscriptionError.prototype)
		this.name = "ChargeTestSubscriptionError"
	}
}
export class GetSubscriptionDiscountUsagesError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionDiscountUsagesError.prototype)
		this.name = "GetSubscriptionDiscountUsagesError"
	}
}
export class AddSubscriptionDiscountError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, AddSubscriptionDiscountError.prototype)
		this.name = "AddSubscriptionDiscountError"
	}
}
export class RemoveSubscriptionDiscountError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, RemoveSubscriptionDiscountError.prototype)
		this.name = "RemoveSubscriptionDiscountError"
	}
}
export class PreviewSubscriptionInvoiceError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, PreviewSubscriptionInvoiceError.prototype)
		this.name = "PreviewSubscriptionInvoiceError"
	}
}
export class GetSubscriptionInvoicesError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionInvoicesError.prototype)
		this.name = "GetSubscriptionInvoicesError"
	}
}
export class PauseSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, PauseSubscriptionError.prototype)
		this.name = "PauseSubscriptionError"
	}
}
export class ResumeSubscriptionError extends SubscriptionError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionNotFoundError | SubscriptionStatusNotAllowedError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, ResumeSubscriptionError.prototype)
		this.name = "ResumeSubscriptionError"
	}
}
