import { CustomerError } from "./CustomerError"
import type { Unrecognized } from "./../../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../../client"
import type { CreateSubscriptionCustomerResponse } from "../../../generated/subscription/customer/CreateSubscriptionCustomerResponse"
import type { DeleteSubscriptionCustomersResponse } from "../../../generated/subscription/customer/DeleteSubscriptionCustomersResponse"
import type { ForbiddenError } from "../../../generated/common/ForbiddenError"
import type { GetSubscriptionCustomerInvoicesResponse } from "../../../generated/subscription/customer/GetSubscriptionCustomerInvoicesResponse"
import type { GetSubscriptionCustomerResponse } from "../../../generated/subscription/customer/GetSubscriptionCustomerResponse"
import type { GetSubscriptionCustomerSubscriptionsResponse } from "../../../generated/subscription/customer/GetSubscriptionCustomerSubscriptionsResponse"
import type { GetSubscriptionCustomersResponse } from "../../../generated/subscription/customer/GetSubscriptionCustomersResponse"
import type { InvalidRequestError } from "../../../generated/common/InvalidRequestError"
import type { Map_String } from "../../../generated/common/Map_String"
import type { MarkSubscriptionCustomersDormantResponse } from "../../../generated/subscription/customer/MarkSubscriptionCustomersDormantResponse"
import type { PageInput } from "../../../generated/common/PageInput"
import type { ResumeSubscriptionCustomersResponse } from "../../../generated/subscription/customer/ResumeSubscriptionCustomersResponse"
import type { RevokeSubscriptionCustomerPaymentMethodResponse } from "../../../generated/subscription/customer/RevokeSubscriptionCustomerPaymentMethodResponse"
import type { SubscriptionAlreadyExistsError } from "../../../generated/common/SubscriptionAlreadyExistsError"
import type { SubscriptionBillingKeyAlreadyRegisteredError } from "../../../generated/subscription/customer/SubscriptionBillingKeyAlreadyRegisteredError"
import type { SubscriptionBillingKeyHasSchedulesError } from "../../../generated/subscription/customer/SubscriptionBillingKeyHasSchedulesError"
import type { SubscriptionBillingKeyModeMismatchError } from "../../../generated/subscription/customer/SubscriptionBillingKeyModeMismatchError"
import type { SubscriptionBillingKeyNotFoundError } from "../../../generated/subscription/customer/SubscriptionBillingKeyNotFoundError"
import type { SubscriptionBillingKeyRevokeFailedError } from "../../../generated/subscription/customer/SubscriptionBillingKeyRevokeFailedError"
import type { SubscriptionCurrencyMismatchError } from "../../../generated/common/SubscriptionCurrencyMismatchError"
import type { SubscriptionCustomerAlreadyExistsError } from "../../../generated/subscription/customer/SubscriptionCustomerAlreadyExistsError"
import type { SubscriptionCustomerCreateSubscriptionInput } from "../../../generated/subscription/customer/SubscriptionCustomerCreateSubscriptionInput"
import type { SubscriptionCustomerDeleteReason } from "../../../generated/subscription/customer/SubscriptionCustomerDeleteReason"
import type { SubscriptionCustomerEmailRequiredError } from "../../../generated/common/SubscriptionCustomerEmailRequiredError"
import type { SubscriptionCustomerFilterInput } from "../../../generated/subscription/customer/SubscriptionCustomerFilterInput"
import type { SubscriptionCustomerHasNoBillingKeyError } from "../../../generated/common/SubscriptionCustomerHasNoBillingKeyError"
import type { SubscriptionCustomerNotFoundError } from "../../../generated/common/SubscriptionCustomerNotFoundError"
import type { SubscriptionDiscountAlreadyAppliedError } from "../../../generated/common/SubscriptionDiscountAlreadyAppliedError"
import type { SubscriptionDiscountArchivedError } from "../../../generated/common/SubscriptionDiscountArchivedError"
import type { SubscriptionDiscountCurrencyMismatchError } from "../../../generated/common/SubscriptionDiscountCurrencyMismatchError"
import type { SubscriptionDiscountNotFoundError } from "../../../generated/common/SubscriptionDiscountNotFoundError"
import type { SubscriptionDiscountProductsNotInSubscriptionError } from "../../../generated/common/SubscriptionDiscountProductsNotInSubscriptionError"
import type { SubscriptionDiscountRedeemByPassedError } from "../../../generated/common/SubscriptionDiscountRedeemByPassedError"
import type { SubscriptionIntervalMismatchError } from "../../../generated/common/SubscriptionIntervalMismatchError"
import type { SubscriptionProductArchivedError } from "../../../generated/common/SubscriptionProductArchivedError"
import type { SubscriptionProductBillingPausedError } from "../../../generated/common/SubscriptionProductBillingPausedError"
import type { SubscriptionProductNotFoundError } from "../../../generated/common/SubscriptionProductNotFoundError"
import type { SubscriptionStatus } from "../../../generated/common/SubscriptionStatus"
import type { UnauthorizedError } from "../../../generated/common/UnauthorizedError"
import type { UpdateSubscriptionCustomerResponse } from "../../../generated/subscription/customer/UpdateSubscriptionCustomerResponse"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function CustomerClient(init: PortOneClientInit): CustomerClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		getSubscriptionCustomers: async (
			options: {
				storeId?: string,
				page: PageInput,
				metadata?: Map_String,
				filter?: SubscriptionCustomerFilterInput,
			}
		): Promise<GetSubscriptionCustomersResponse> => {
			const {
				storeId,
				page,
				metadata,
				filter,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
				metadata,
				filter,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/customers?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionCustomersError(await response.json())
			}
			return response.json()
		},
		createSubscriptionCustomer: async (
			options?: {
				storeId?: string,
				id?: string,
				name?: string,
				email?: string,
				phoneNumber?: string,
				businessRegistrationNumber?: string,
				billingKey?: string,
				metadata?: Map_String,
				memo?: string,
				subscription?: SubscriptionCustomerCreateSubscriptionInput,
				createOnly?: boolean,
			}
		): Promise<CreateSubscriptionCustomerResponse> => {
			const storeId = options?.storeId
			const id = options?.id
			const name = options?.name
			const email = options?.email
			const phoneNumber = options?.phoneNumber
			const businessRegistrationNumber = options?.businessRegistrationNumber
			const billingKey = options?.billingKey
			const metadata = options?.metadata
			const memo = options?.memo
			const subscription = options?.subscription
			const createOnly = options?.createOnly
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				id,
				name,
				email,
				phoneNumber,
				businessRegistrationNumber,
				billingKey,
				metadata,
				memo,
				subscription,
				createOnly,
			})
			const response = await fetch(
				new URL("/customers", baseUrl),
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
				throw new CreateSubscriptionCustomerError(await response.json())
			}
			return response.json()
		},
		deleteSubscriptionCustomers: async (
			options: {
				storeId?: string,
				customerIds: string[],
				reason: SubscriptionCustomerDeleteReason,
				reasonDetail?: string,
			}
		): Promise<DeleteSubscriptionCustomersResponse> => {
			const {
				storeId,
				customerIds,
				reason,
				reasonDetail,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				customerIds,
				reason,
				reasonDetail,
			})
			const response = await fetch(
				new URL("/customers/delete", baseUrl),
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
				throw new DeleteSubscriptionCustomersError(await response.json())
			}
			return response.json()
		},
		markSubscriptionCustomersDormant: async (
			options: {
				storeId?: string,
				customerIds: string[],
			}
		): Promise<MarkSubscriptionCustomersDormantResponse> => {
			const {
				storeId,
				customerIds,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				customerIds,
			})
			const response = await fetch(
				new URL("/customers/mark-dormant", baseUrl),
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
				throw new MarkSubscriptionCustomersDormantError(await response.json())
			}
			return response.json()
		},
		resumeSubscriptionCustomers: async (
			options: {
				storeId?: string,
				customerIds: string[],
			}
		): Promise<ResumeSubscriptionCustomersResponse> => {
			const {
				storeId,
				customerIds,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				customerIds,
			})
			const response = await fetch(
				new URL("/customers/resume", baseUrl),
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
				throw new ResumeSubscriptionCustomersError(await response.json())
			}
			return response.json()
		},
		getSubscriptionCustomer: async (
			options: {
				customerId: string,
				storeId?: string,
			}
		): Promise<GetSubscriptionCustomerResponse> => {
			const {
				customerId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/customers/${encodePathParameter(customerId)}?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionCustomerError(await response.json())
			}
			return response.json()
		},
		updateSubscriptionCustomer: async (
			options: {
				customerId: string,
				storeId?: string,
				name?: string,
				email?: string,
				phoneNumber?: string,
				businessRegistrationNumber?: string,
				metadata?: Map_String,
				memo?: string,
			}
		): Promise<UpdateSubscriptionCustomerResponse> => {
			const {
				customerId,
				storeId,
				name,
				email,
				phoneNumber,
				businessRegistrationNumber,
				metadata,
				memo,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				name,
				email,
				phoneNumber,
				businessRegistrationNumber,
				metadata,
				memo,
			})
			const response = await fetch(
				new URL(`/customers/${encodePathParameter(customerId)}`, baseUrl),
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
				throw new UpdateSubscriptionCustomerError(await response.json())
			}
			return response.json()
		},
		getSubscriptionCustomerInvoices: async (
			options: {
				customerId: string,
				storeId?: string,
				page: PageInput,
				from?: string,
				to?: string,
			}
		): Promise<GetSubscriptionCustomerInvoicesResponse> => {
			const {
				customerId,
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
				new URL(`/customers/${encodePathParameter(customerId)}/invoices?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionCustomerInvoicesError(await response.json())
			}
			return response.json()
		},
		revokeSubscriptionCustomerPaymentMethod: async (
			options: {
				customerId: string,
				storeId?: string,
				reason?: string,
			}
		): Promise<RevokeSubscriptionCustomerPaymentMethodResponse> => {
			const {
				customerId,
				storeId,
				reason,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				reason,
			})
			const response = await fetch(
				new URL(`/customers/${encodePathParameter(customerId)}/payment-method/revoke`, baseUrl),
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
				throw new RevokeSubscriptionCustomerPaymentMethodError(await response.json())
			}
			return response.json()
		},
		getSubscriptionCustomerSubscriptions: async (
			options: {
				customerId: string,
				storeId?: string,
				page: PageInput,
				status?: SubscriptionStatus,
			}
		): Promise<GetSubscriptionCustomerSubscriptionsResponse> => {
			const {
				customerId,
				storeId,
				page,
				status,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
				status,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/customers/${encodePathParameter(customerId)}/subscriptions?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionCustomerSubscriptionsError(await response.json())
			}
			return response.json()
		},
	}
}
export type CustomerClient = {
	/**
	 * 구독 고객 다건 조회
	 *
	 * 조건에 맞는 구독 고객 리스트를 생성 시각 역순으로 조회합니다. 삭제된 고객은 조회되지 않습니다. 결제 구분별 고객 수를 함께 반환합니다.
	 *
	 * @throws {@link GetSubscriptionCustomersError}
	 */
	getSubscriptionCustomers: (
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
			 * 사용자 정의 데이터
			 *
			 * 입력한 key-value가 모두 일치하는 고객만 조회합니다.
			 */
			metadata?: Map_String,
			/** 조회 조건 */
			filter?: SubscriptionCustomerFilterInput,
		}
	) => Promise<GetSubscriptionCustomersResponse>
	/**
	 * 구독 고객 등록
	 *
	 * 구독 고객을 등록합니다. 빌링키를 함께 보내면 결제수단까지 등록하고, 보내지 않으면 결제수단 없이 고객만 등록합니다. 이미 있는 고객이면 입력한 필드만 갱신하며, 새 고객만 등록하려면 createOnly를 사용합니다. 이미 빌링키가 있는 고객에 빌링키를 보내면 새 빌링키로 교체하며, 이전 빌링키는 해지하지 않습니다. 삭제된 고객의 아이디로는 다시 등록할 수 없습니다.
	 *
	 * @throws {@link CreateSubscriptionCustomerError}
	 */
	createSubscriptionCustomer: (
		options?: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 고객 아이디
			 *
			 * 미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신하고, createOnly가 true면 갱신하지 않고 실패합니다.
			 */
			id?: string,
			/**
			 * 고객명
			 *
			 * 신규 고객이면 필수입니다.
			 */
			name?: string,
			/** 이메일 */
			email?: string,
			/** 휴대폰 번호 */
			phoneNumber?: string,
			/** 사업자등록번호 */
			businessRegistrationNumber?: string,
			/**
			 * 등록할 빌링키
			 *
			 * 해당 상점에서 발급된 카드·페이팔·간편결제 빌링키여야 합니다. 미입력 시 결제수단 없이 고객만 등록하며, 기존 고객이면 빌링키를 바꾸지 않습니다. 구독을 함께 만들려면 필수입니다.
			 */
			billingKey?: string,
			/**
			 * 사용자 정의 데이터
			 *
			 * 입력한 값으로 전체를 교체합니다.
			 */
			metadata?: Map_String,
			/**
			 * 메모
			 *
			 * 고객사 내부 메모입니다.
			 */
			memo?: string,
			/**
			 * 함께 만들 구독
			 *
			 * 입력하면 고객 등록과 구독 생성을 한 번에 처리합니다. 구독 생성이 실패하면 고객도 만들지 않습니다.
			 */
			subscription?: SubscriptionCustomerCreateSubscriptionInput,
			/**
			 * 신규 등록 전용 여부
			 *
			 * true면 새 고객만 등록합니다. 입력한 아이디의 고객이 이미 있으면 갱신하지 않고 실패합니다. 미입력 시 false입니다.
			 */
			createOnly?: boolean,
		}
	) => Promise<CreateSubscriptionCustomerResponse>
	/**
	 * 구독 고객 일괄 삭제
	 *
	 * 고른 고객을 한 번에 삭제합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 되돌릴 수 없습니다. 고객의 끝나지 않은 구독을 모두 해지하고, 등록된 빌링키를 해지한 뒤 고객을 삭제하며, 삭제하면서 고객의 개인정보(이름·이메일·휴대폰 번호·사업자등록번호·메모·사용자 정의 데이터·결제수단 정보)를 지웁니다. 인보이스가 하나라도 있는 고객은 삭제하지 않고 구독과 빌링키도 그대로 둡니다. 빌링키 해지가 실패한 고객은 삭제하지 않으며(구독은 이미 해지된 상태로 남습니다), 다시 요청하면 처음 고른 삭제 사유로 이어서 처리합니다. 삭제된 고객은 조회되지 않고 그 아이디로 다시 등록할 수 없습니다. 구독 기록은 고객 아이디로만 남습니다. 이미 삭제된 고객은 그대로 성공으로 처리합니다.
	 *
	 * @throws {@link DeleteSubscriptionCustomersError}
	 */
	deleteSubscriptionCustomers: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 고객 아이디 리스트
			 *
			 * 최대 100건이며 겹치면 안 됩니다.
			 */
			customerIds: string[],
			/**
			 * 삭제 사유
			 *
			 * 고른 고객 모두에 똑같이 기록합니다.
			 */
			reason: SubscriptionCustomerDeleteReason,
			/**
			 * 상세 사유
			 *
			 * 삭제 사유가 기타일 때만 입력할 수 있으며 500자까지입니다. 저장하지 않고 빌링키 해지 사유로 결제사에만 전달합니다.
			 */
			reasonDetail?: string,
		}
	) => Promise<DeleteSubscriptionCustomersResponse>
	/**
	 * 구독 고객 일괄 휴면 전환
	 *
	 * 고른 고객을 한 번에 휴면으로 전환합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 휴면 고객의 구독은 결제일이 와도 새 인보이스를 만들지 않습니다. 이미 만들어진 인보이스와 수동 청구·재시도는 막지 않습니다. 이미 휴면인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.
	 *
	 * @throws {@link MarkSubscriptionCustomersDormantError}
	 */
	markSubscriptionCustomersDormant: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 고객 아이디 리스트
			 *
			 * 최대 100건이며 겹치면 안 됩니다.
			 */
			customerIds: string[],
		}
	) => Promise<MarkSubscriptionCustomersDormantResponse>
	/**
	 * 구독 고객 일괄 재개
	 *
	 * 고른 휴면 고객을 한 번에 재개합니다. 최대 100건이며 아이디가 겹치면 안 됩니다. 재개해도 곧바로 결제하지 않으며, 휴면 동안 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다. 이미 활성인 고객은 그대로 성공으로 처리합니다. 처리하지 못한 건은 사유를 담고 나머지는 진행합니다.
	 *
	 * @throws {@link ResumeSubscriptionCustomersError}
	 */
	resumeSubscriptionCustomers: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 고객 아이디 리스트
			 *
			 * 최대 100건이며 겹치면 안 됩니다.
			 */
			customerIds: string[],
		}
	) => Promise<ResumeSubscriptionCustomersResponse>
	/**
	 * 구독 고객 조회
	 *
	 * 주어진 아이디로 구독 고객을 조회합니다.
	 *
	 * @throws {@link GetSubscriptionCustomerError}
	 */
	getSubscriptionCustomer: (
		options: {
			/** 고객 아이디 */
			customerId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<GetSubscriptionCustomerResponse>
	/**
	 * 구독 고객 정보 수정
	 *
	 * 구독 고객의 정보를 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 아이디와 빌링키는 바꿀 수 없습니다.
	 *
	 * @throws {@link UpdateSubscriptionCustomerError}
	 */
	updateSubscriptionCustomer: (
		options: {
			/** 고객 아이디 */
			customerId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 고객명
			 *
			 * null을 보내도 무시됩니다.
			 */
			name?: string,
			/**
			 * 이메일
			 *
			 * 변경은 다음 인보이스 메일부터 반영됩니다. null을 보내면 지웁니다.
			 */
			email?: string,
			/**
			 * 휴대폰 번호
			 *
			 * null을 보내면 지웁니다.
			 */
			phoneNumber?: string,
			/**
			 * 사업자등록번호
			 *
			 * null을 보내면 지웁니다.
			 */
			businessRegistrationNumber?: string,
			/**
			 * 사용자 정의 데이터
			 *
			 * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
			 */
			metadata?: Map_String,
			/**
			 * 메모
			 *
			 * 고객사 내부 메모입니다. null을 보내면 지웁니다.
			 */
			memo?: string,
		}
	) => Promise<UpdateSubscriptionCustomerResponse>
	/**
	 * 고객의 인보이스 다건 조회
	 *
	 * 한 고객의 모든 구독 인보이스를 청구 일시 역순으로 조회합니다.
	 *
	 * @throws {@link GetSubscriptionCustomerInvoicesError}
	 */
	getSubscriptionCustomerInvoices: (
		options: {
			/** 고객 아이디 */
			customerId: string,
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
	) => Promise<GetSubscriptionCustomerInvoicesResponse>
	/**
	 * 구독 고객 결제수단 해지
	 *
	 * 고객의 현재 빌링키를 해지합니다. 구독은 유지되지만 빌링키가 없는 동안에는 청구일이 와도 인보이스를 만들지 않습니다. 빌링키를 다시 등록하면 지난 회차는 청구하지 않고 다음 청구일부터 청구합니다.
	 *
	 * @throws {@link RevokeSubscriptionCustomerPaymentMethodError}
	 */
	revokeSubscriptionCustomerPaymentMethod: (
		options: {
			/** 고객 아이디 */
			customerId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 해지 사유
			 *
			 * 일부 결제사가 필수로 요구하므로 채워 보내는 것을 권장합니다.
			 */
			reason?: string,
		}
	) => Promise<RevokeSubscriptionCustomerPaymentMethodResponse>
	/**
	 * 고객의 구독 다건 조회
	 *
	 * 한 고객의 구독을 생성일 역순으로 조회합니다.
	 *
	 * @throws {@link GetSubscriptionCustomerSubscriptionsError}
	 */
	getSubscriptionCustomerSubscriptions: (
		options: {
			/** 고객 아이디 */
			customerId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 페이지 정보 */
			page: PageInput,
			/** 구독 상태 */
			status?: SubscriptionStatus,
		}
	) => Promise<GetSubscriptionCustomerSubscriptionsResponse>
}
export class GetSubscriptionCustomersError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionCustomersError.prototype)
		this.name = "GetSubscriptionCustomersError"
	}
}
export class CreateSubscriptionCustomerError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionAlreadyExistsError | SubscriptionBillingKeyAlreadyRegisteredError | SubscriptionBillingKeyModeMismatchError | SubscriptionBillingKeyNotFoundError | SubscriptionCurrencyMismatchError | SubscriptionCustomerAlreadyExistsError | SubscriptionCustomerEmailRequiredError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionCustomerNotFoundError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionIntervalMismatchError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionAlreadyExistsError | SubscriptionBillingKeyAlreadyRegisteredError | SubscriptionBillingKeyModeMismatchError | SubscriptionBillingKeyNotFoundError | SubscriptionCurrencyMismatchError | SubscriptionCustomerAlreadyExistsError | SubscriptionCustomerEmailRequiredError | SubscriptionCustomerHasNoBillingKeyError | SubscriptionCustomerNotFoundError | SubscriptionDiscountAlreadyAppliedError | SubscriptionDiscountArchivedError | SubscriptionDiscountCurrencyMismatchError | SubscriptionDiscountNotFoundError | SubscriptionDiscountProductsNotInSubscriptionError | SubscriptionDiscountRedeemByPassedError | SubscriptionIntervalMismatchError | SubscriptionProductArchivedError | SubscriptionProductBillingPausedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreateSubscriptionCustomerError.prototype)
		this.name = "CreateSubscriptionCustomerError"
	}
}
export class DeleteSubscriptionCustomersError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, DeleteSubscriptionCustomersError.prototype)
		this.name = "DeleteSubscriptionCustomersError"
	}
}
export class MarkSubscriptionCustomersDormantError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, MarkSubscriptionCustomersDormantError.prototype)
		this.name = "MarkSubscriptionCustomersDormantError"
	}
}
export class ResumeSubscriptionCustomersError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, ResumeSubscriptionCustomersError.prototype)
		this.name = "ResumeSubscriptionCustomersError"
	}
}
export class GetSubscriptionCustomerError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionCustomerError.prototype)
		this.name = "GetSubscriptionCustomerError"
	}
}
export class UpdateSubscriptionCustomerError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerEmailRequiredError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerEmailRequiredError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, UpdateSubscriptionCustomerError.prototype)
		this.name = "UpdateSubscriptionCustomerError"
	}
}
export class GetSubscriptionCustomerInvoicesError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionCustomerInvoicesError.prototype)
		this.name = "GetSubscriptionCustomerInvoicesError"
	}
}
export class RevokeSubscriptionCustomerPaymentMethodError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionBillingKeyHasSchedulesError | SubscriptionBillingKeyRevokeFailedError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionBillingKeyHasSchedulesError | SubscriptionBillingKeyRevokeFailedError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, RevokeSubscriptionCustomerPaymentMethodError.prototype)
		this.name = "RevokeSubscriptionCustomerPaymentMethodError"
	}
}
export class GetSubscriptionCustomerSubscriptionsError extends CustomerError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionCustomerNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionCustomerSubscriptionsError.prototype)
		this.name = "GetSubscriptionCustomerSubscriptionsError"
	}
}
