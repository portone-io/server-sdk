import { TransferError } from "./TransferError"
import type { Unrecognized } from "./../../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../../client"
import type { CreateManualTransferResponse } from "../../../generated/platform/transfer/CreateManualTransferResponse"
import type { CreateOrderCancelTransferResponse } from "../../../generated/platform/transfer/CreateOrderCancelTransferResponse"
import type { CreateOrderTransferResponse } from "../../../generated/platform/transfer/CreateOrderTransferResponse"
import type { CreatePlatformOrderCancelTransferBodyDiscount } from "../../../generated/platform/transfer/CreatePlatformOrderCancelTransferBodyDiscount"
import type { CreatePlatformOrderCancelTransferBodyExternalCancellationDetail } from "../../../generated/platform/transfer/CreatePlatformOrderCancelTransferBodyExternalCancellationDetail"
import type { CreatePlatformOrderCancelTransferBodyOrderDetail } from "../../../generated/platform/transfer/CreatePlatformOrderCancelTransferBodyOrderDetail"
import type { CreatePlatformOrderTransferBodyAdditionalFee } from "../../../generated/platform/transfer/CreatePlatformOrderTransferBodyAdditionalFee"
import type { CreatePlatformOrderTransferBodyDiscount } from "../../../generated/platform/transfer/CreatePlatformOrderTransferBodyDiscount"
import type { CreatePlatformOrderTransferBodyExternalPaymentDetail } from "../../../generated/platform/transfer/CreatePlatformOrderTransferBodyExternalPaymentDetail"
import type { CreatePlatformOrderTransferBodyOrderDetail } from "../../../generated/platform/transfer/CreatePlatformOrderTransferBodyOrderDetail"
import type { Currency } from "../../../generated/common/Currency"
import type { DeletePlatformTransferResponse } from "../../../generated/platform/transfer/DeletePlatformTransferResponse"
import type { ForbiddenError } from "../../../generated/common/ForbiddenError"
import type { GetPlatformTransferSummariesResponse } from "../../../generated/platform/transfer/GetPlatformTransferSummariesResponse"
import type { InvalidRequestError } from "../../../generated/common/InvalidRequestError"
import type { PageInput } from "../../../generated/common/PageInput"
import type { PlatformAdditionalFeePoliciesNotFoundError } from "../../../generated/platform/transfer/PlatformAdditionalFeePoliciesNotFoundError"
import type { PlatformAdditionalFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError } from "../../../generated/platform/transfer/PlatformAdditionalFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError"
import type { PlatformCancelOrderTransfersExistsError } from "../../../generated/platform/transfer/PlatformCancelOrderTransfersExistsError"
import type { PlatformCancellableAmountExceededError } from "../../../generated/platform/transfer/PlatformCancellableAmountExceededError"
import type { PlatformCancellableDiscountAmountExceededError } from "../../../generated/platform/transfer/PlatformCancellableDiscountAmountExceededError"
import type { PlatformCancellableDiscountTaxFreeAmountExceededError } from "../../../generated/platform/transfer/PlatformCancellableDiscountTaxFreeAmountExceededError"
import type { PlatformCancellableProductQuantityExceededError } from "../../../generated/platform/transfer/PlatformCancellableProductQuantityExceededError"
import type { PlatformCancellationAndPaymentTypeMismatchedError } from "../../../generated/platform/transfer/PlatformCancellationAndPaymentTypeMismatchedError"
import type { PlatformCancellationNotFoundError } from "../../../generated/platform/transfer/PlatformCancellationNotFoundError"
import type { PlatformCannotSpecifyTransferError } from "../../../generated/platform/transfer/PlatformCannotSpecifyTransferError"
import type { PlatformContractNotFoundError } from "../../../generated/platform/PlatformContractNotFoundError"
import type { PlatformContractPlatformFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError } from "../../../generated/platform/transfer/PlatformContractPlatformFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError"
import type { PlatformCurrencyNotSupportedError } from "../../../generated/platform/PlatformCurrencyNotSupportedError"
import type { PlatformDiscountSharePoliciesNotFoundError } from "../../../generated/platform/transfer/PlatformDiscountSharePoliciesNotFoundError"
import type { PlatformDiscountSharePolicyIdDuplicatedError } from "../../../generated/platform/transfer/PlatformDiscountSharePolicyIdDuplicatedError"
import type { PlatformNegativeAmountNotAllowedError } from "../../../generated/platform/transfer/PlatformNegativeAmountNotAllowedError"
import type { PlatformNotEnabledError } from "../../../generated/platform/PlatformNotEnabledError"
import type { PlatformOrderDetailMismatchedError } from "../../../generated/platform/transfer/PlatformOrderDetailMismatchedError"
import type { PlatformOrderTransferAlreadyCancelledError } from "../../../generated/platform/transfer/PlatformOrderTransferAlreadyCancelledError"
import type { PlatformPartnerNotFoundError } from "../../../generated/platform/PlatformPartnerNotFoundError"
import type { PlatformPaymentNotFoundError } from "../../../generated/platform/transfer/PlatformPaymentNotFoundError"
import type { PlatformProductIdDuplicatedError } from "../../../generated/platform/transfer/PlatformProductIdDuplicatedError"
import type { PlatformProductIdNotFoundError } from "../../../generated/platform/transfer/PlatformProductIdNotFoundError"
import type { PlatformSettlementAmountExceededError } from "../../../generated/platform/transfer/PlatformSettlementAmountExceededError"
import type { PlatformSettlementCancelAmountExceededPortOneCancelError } from "../../../generated/platform/transfer/PlatformSettlementCancelAmountExceededPortOneCancelError"
import type { PlatformSettlementDateEarlierThanSettlementStartDateError } from "../../../generated/platform/transfer/PlatformSettlementDateEarlierThanSettlementStartDateError"
import type { PlatformSettlementParameterNotFoundError } from "../../../generated/platform/transfer/PlatformSettlementParameterNotFoundError"
import type { PlatformSettlementPaymentAmountExceededPortOnePaymentError } from "../../../generated/platform/transfer/PlatformSettlementPaymentAmountExceededPortOnePaymentError"
import type { PlatformSettlementSupplyWithVatAmountExceededPortOnePaymentError } from "../../../generated/platform/transfer/PlatformSettlementSupplyWithVatAmountExceededPortOnePaymentError"
import type { PlatformSettlementTaxFreeAmountExceededPortOnePaymentError } from "../../../generated/platform/transfer/PlatformSettlementTaxFreeAmountExceededPortOnePaymentError"
import type { PlatformTransfer } from "../../../generated/platform/transfer/PlatformTransfer"
import type { PlatformTransferAlreadyExistsError } from "../../../generated/platform/transfer/PlatformTransferAlreadyExistsError"
import type { PlatformTransferDiscountSharePolicyNotFoundError } from "../../../generated/platform/transfer/PlatformTransferDiscountSharePolicyNotFoundError"
import type { PlatformTransferFilterInput } from "../../../generated/platform/transfer/PlatformTransferFilterInput"
import type { PlatformTransferIdAlreadyUsedError } from "../../../generated/platform/transfer/PlatformTransferIdAlreadyUsedError"
import type { PlatformTransferNonDeletableStatusError } from "../../../generated/platform/transfer/PlatformTransferNonDeletableStatusError"
import type { PlatformTransferNotFoundError } from "../../../generated/platform/transfer/PlatformTransferNotFoundError"
import type { PlatformUserDefinedPropertyKeyValue } from "../../../generated/platform/transfer/PlatformUserDefinedPropertyKeyValue"
import type { PlatformUserDefinedPropertyNotFoundError } from "../../../generated/platform/PlatformUserDefinedPropertyNotFoundError"
import type { TransferParameters } from "../../../generated/platform/transfer/TransferParameters"
import type { UnauthorizedError } from "../../../generated/common/UnauthorizedError"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function TransferClient(init: PortOneClientInit): TransferClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		downloadPlatformTransferSheet: async (
			options?: {
				test?: boolean,
				filter?: PlatformTransferFilterInput,
				fields?: string[],
			}
		): Promise<string> => {
			const test = options?.test
			const filter = options?.filter
			const fields = options?.fields
			const requestBody = JSON.stringify({
				filter,
				fields,
			})
			const query = [
				["test", test],
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/platform/transfer-summaries/sheet-file?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new DownloadPlatformTransferSheetError(await response.json())
			}
			return response.text()
		},
		getPlatformTransferSummaries: async (
			options?: {
				test?: boolean,
				page?: PageInput,
				filter?: PlatformTransferFilterInput,
			}
		): Promise<GetPlatformTransferSummariesResponse> => {
			const test = options?.test
			const page = options?.page
			const filter = options?.filter
			const requestBody = JSON.stringify({
				page,
				filter,
			})
			const query = [
				["test", test],
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/platform/transfer-summaries?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetPlatformTransferSummariesError(await response.json())
			}
			return response.json()
		},
		createPlatformManualTransfer: async (
			options: {
				test?: boolean,
				partnerId: string,
				memo?: string,
				settlementAmount: number,
				settlementTaxFreeAmount?: number,
				settlementDate: string,
				isForTest?: boolean,
				userDefinedProperties?: PlatformUserDefinedPropertyKeyValue[],
				id?: string,
				settlementCurrency?: Currency,
			}
		): Promise<CreateManualTransferResponse> => {
			const {
				test,
				partnerId,
				memo,
				settlementAmount,
				settlementTaxFreeAmount,
				settlementDate,
				isForTest,
				userDefinedProperties,
				id,
				settlementCurrency,
			} = options
			const requestBody = JSON.stringify({
				partnerId,
				memo,
				settlementAmount,
				settlementTaxFreeAmount,
				settlementDate,
				isForTest,
				userDefinedProperties,
				id,
				settlementCurrency,
			})
			const query = [
				["test", test],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/platform/transfers/manual?${query}`, baseUrl),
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
				throw new CreatePlatformManualTransferError(await response.json())
			}
			return response.json()
		},
		createPlatformOrderCancelTransfer: async (
			options: {
				test?: boolean,
				partnerId?: string,
				paymentId?: string,
				transferId?: string,
				cancellationId: string,
				memo?: string,
				orderDetail?: CreatePlatformOrderCancelTransferBodyOrderDetail,
				taxFreeAmount?: number,
				discounts: CreatePlatformOrderCancelTransferBodyDiscount[],
				settlementStartDate?: string,
				settlementDate?: string,
				externalCancellationDetail?: CreatePlatformOrderCancelTransferBodyExternalCancellationDetail,
				isForTest?: boolean,
				userDefinedProperties?: PlatformUserDefinedPropertyKeyValue[],
				id?: string,
			}
		): Promise<CreateOrderCancelTransferResponse> => {
			const {
				test,
				partnerId,
				paymentId,
				transferId,
				cancellationId,
				memo,
				orderDetail,
				taxFreeAmount,
				discounts,
				settlementStartDate,
				settlementDate,
				externalCancellationDetail,
				isForTest,
				userDefinedProperties,
				id,
			} = options
			const requestBody = JSON.stringify({
				partnerId,
				paymentId,
				transferId,
				cancellationId,
				memo,
				orderDetail,
				taxFreeAmount,
				discounts,
				settlementStartDate,
				settlementDate,
				externalCancellationDetail,
				isForTest,
				userDefinedProperties,
				id,
			})
			const query = [
				["test", test],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/platform/transfers/order-cancel?${query}`, baseUrl),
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
				throw new CreatePlatformOrderCancelTransferError(await response.json())
			}
			return response.json()
		},
		createPlatformOrderTransfer: async (
			options: {
				test?: boolean,
				partnerId: string,
				contractId?: string,
				memo?: string,
				paymentId: string,
				orderDetail: CreatePlatformOrderTransferBodyOrderDetail,
				taxFreeAmount?: number,
				settlementStartDate?: string,
				settlementDate?: string,
				discounts: CreatePlatformOrderTransferBodyDiscount[],
				additionalFees: CreatePlatformOrderTransferBodyAdditionalFee[],
				externalPaymentDetail?: CreatePlatformOrderTransferBodyExternalPaymentDetail,
				isForTest?: boolean,
				parameters?: TransferParameters,
				userDefinedProperties?: PlatformUserDefinedPropertyKeyValue[],
				id?: string,
			}
		): Promise<CreateOrderTransferResponse> => {
			const {
				test,
				partnerId,
				contractId,
				memo,
				paymentId,
				orderDetail,
				taxFreeAmount,
				settlementStartDate,
				settlementDate,
				discounts,
				additionalFees,
				externalPaymentDetail,
				isForTest,
				parameters,
				userDefinedProperties,
				id,
			} = options
			const requestBody = JSON.stringify({
				partnerId,
				contractId,
				memo,
				paymentId,
				orderDetail,
				taxFreeAmount,
				settlementStartDate,
				settlementDate,
				discounts,
				additionalFees,
				externalPaymentDetail,
				isForTest,
				parameters,
				userDefinedProperties,
				id,
			})
			const query = [
				["test", test],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/platform/transfers/order?${query}`, baseUrl),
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
				throw new CreatePlatformOrderTransferError(await response.json())
			}
			return response.json()
		},
		getPlatformTransfer: async (
			options: {
				id: string,
				test?: boolean,
			}
		): Promise<PlatformTransfer> => {
			const {
				id,
				test,
			} = options
			const query = [
				["test", test],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/platform/transfers/${encodePathParameter(id)}?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetPlatformTransferError(await response.json())
			}
			return response.json()
		},
		deletePlatformTransfer: async (
			options: {
				id: string,
				test?: boolean,
			}
		): Promise<DeletePlatformTransferResponse> => {
			const {
				id,
				test,
			} = options
			const query = [
				["test", test],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/platform/transfers/${encodePathParameter(id)}?${query}`, baseUrl),
				{
					method: "DELETE",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new DeletePlatformTransferError(await response.json())
			}
			return response.json()
		},
	}
}
export type TransferClient = {
	/**
	 * 정산 상세 내역 다운로드
	 *
	 * 정산 상세 내역을 csv 파일로 다운로드 합니다.
	 *
	 * @throws {@link DownloadPlatformTransferSheetError}
	 */
	downloadPlatformTransferSheet: (
		options?: {
			/**
			 * 테스트 모드 여부
			 *
			 * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			test?: boolean,
			/**
			 * 컬럼 키 목록
			 *
			 * - TRANSFER_MEMO:  메모
			 * - TRANSFER_TYPE: 정산 유형
			 * - TRANSFER_STATUS:  상태
			 * - TRANSFER_ID: 정산 아이디
			 * - TRANSFER_SETTLEMENT_DATE:  정산일
			 * - TRANSFER_SETTLEMENT_AMOUNT: 정산 금액
			 * - TRANSFER_SETTLEMENT_TAX_FREE_AMOUNT: 정산 면세액
			 * - TRANSFER_SETTLEMENT_CURRENCY: 정산 통화
			 * - TRANSFER_SETTLEMENT_START_DATE: 정산 시작일
			 * - TRANSFER_ORDER_NAME:  주문명
			 * - TRANSFER_ORDER_AMOUNT: 주문 금액
			 * - TRANSFER_ORDER_TAX_FREE_AMOUNT: 주문 면세액
			 * - TRANSFER_PAYMENT_ID: 주문 번호
			 * - TRANSFER_PAYMENT_METHOD: 결제 수단
			 * - TRANSFER_PAYMENT_AMOUNT: 결제 금액
			 * - TRANSFER_PAYMENT_SUPPLY_AMOUNT: 결제 공급가액
			 * - TRANSFER_PAYMENT_VAT_AMOUNT: 결제 부가세액
			 * - TRANSFER_PAYMENT_TAX_FREE_AMOUNT: 결제 면세액
			 * - TRANSFER_PAYMENT_VAT_BURDEN_AMOUNT: 결제 부가세 부담금
			 * - TRANSFER_PLATFORM_FEE:  중개수수료
			 * - TRANSFER_PLATFORM_FEE_VAT: 중개수수료 부가세 부담금
			 * - TRANSFER_CONTRACT_ID: 계약 아이디
			 * - TRANSFER_CONTRACT_NAME: 계약 이름
			 * - TRANSFER_DISCOUNT_AMOUNT: 할인 금액
			 * - TRANSFER_DISCOUNT_TAX_FREE_AMOUNT: 할인 면세액
			 * - TRANSFER_DISCOUNT_SHARE_AMOUNT: 할인 분담금
			 * - TRANSFER_DISCOUNT_SHARE_TAX_FREE_AMOUNT: 할인 면세 분담금
			 * - TRANSFER_ADDITIONAL_FEE:  추가수수료
			 * - TRANSFER_ADDITIONAL_FEE_VAT: 추가수수료 부가세 부담금
			 * - TRANSFER_{UserDefinedProperty.Key}
			 * - FORMULA_{UserDefinedFormula.Key}
			 * - PARTNER_* : 파트너 컬럼 키 사용 가능(w/o PARTNER_STATUS_UPDATED_AT)
			 */
			filter?: PlatformTransferFilterInput,
			fields?: string[],
		}
	) => Promise<string>
	/**
	 * 정산건 다건 조회
	 *
	 * 성공 응답으로 조회된 정산건 요약 리스트와 페이지 정보가 반환됩니다.
	 *
	 * @throws {@link GetPlatformTransferSummariesError}
	 */
	getPlatformTransferSummaries: (
		options?: {
			/**
			 * 테스트 모드 여부
			 *
			 * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			test?: boolean,
			/** 요청할 페이지 정보 */
			page?: PageInput,
			/** 조회할 정산건 조건 필터 */
			filter?: PlatformTransferFilterInput,
		}
	) => Promise<GetPlatformTransferSummariesResponse>
	/**
	 * 수기 정산건 생성
	 *
	 * 성공 응답으로 생성된 수기 정산건 객체가 반환됩니다.
	 *
	 * @throws {@link CreatePlatformManualTransferError}
	 */
	createPlatformManualTransfer: (
		options: {
			/**
			 * 테스트 모드 여부
			 *
			 * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			test?: boolean,
			/** 파트너 아이디 */
			partnerId: string,
			/** 메모 */
			memo?: string,
			/**
			 * 정산 금액
			 * (int64)
			 */
			settlementAmount: number,
			/**
			 * 정산 면세 금액
			 * (int64)
			 */
			settlementTaxFreeAmount?: number,
			/**
			 * 정산 일
			 *
			 * 날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
			 * (yyyy-MM-dd)
			 */
			settlementDate: string,
			/**
			 * 테스트 모드 여부
			 *
			 * Query Parameter의 test에 값이 제공된 경우 Query Parameter의 test를 사용하고 해당 값은 무시됩니다.
			 * Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			isForTest?: boolean,
			/** 사용자 정의 속성 */
			userDefinedProperties?: PlatformUserDefinedPropertyKeyValue[],
			/**
			 * 생성할 정산건 아이디
			 *
			 * 명시하지 않으면 id 가 임의로 생성됩니다.
			 */
			id?: string,
			/** 정산 통화 */
			settlementCurrency?: Currency,
		}
	) => Promise<CreateManualTransferResponse>
	/**
	 * 주문 취소 정산건 생성
	 *
	 * 성공 응답으로 생성된 주문 취소 정산건 객체가 반환됩니다.
	 *
	 * @throws {@link CreatePlatformOrderCancelTransferError}
	 */
	createPlatformOrderCancelTransfer: (
		options: {
			/**
			 * 테스트 모드 여부
			 *
			 * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			test?: boolean,
			/** 파트너 아이디 */
			partnerId?: string,
			/** 결제 아이디 */
			paymentId?: string,
			/** 정산건 아이디 */
			transferId?: string,
			/** 취소 내역 아이디 */
			cancellationId: string,
			/** 메모 */
			memo?: string,
			/** 주문 취소 정보 */
			orderDetail?: CreatePlatformOrderCancelTransferBodyOrderDetail,
			/**
			 * 주문 취소 면세 금액
			 *
			 * 주문 취소 항목과 취소 면세 금액을 같이 전달하시면 최종 취소 면세 금액은 주문 취소 항목의 면세 금액이 아닌 전달해주신 취소 면세 금액으로 적용됩니다.
			 * (int64)
			 */
			taxFreeAmount?: number,
			/** 할인 정보 */
			discounts: CreatePlatformOrderCancelTransferBodyDiscount[],
			/**
			 * 정산 시작일
			 *
			 * 날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
			 * (yyyy-MM-dd)
			 */
			settlementStartDate?: string,
			/**
			 * 정산일
			 *
			 * 날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
			 * (yyyy-MM-dd)
			 */
			settlementDate?: string,
			/**
			 * 외부 결제 상세 정보
			 *
			 * 해당 정보가 존재하는 경우 외부 결제 취소 정산건으로 등록되고, 존재하지않은 경우 포트원 결제 취소 정산건으로 등록됩니다.
			 */
			externalCancellationDetail?: CreatePlatformOrderCancelTransferBodyExternalCancellationDetail,
			/**
			 * 테스트 모드 여부
			 *
			 * Query Parameter의 test에 값이 제공된 경우 Query Parameter의 test를 사용하고 해당 값은 무시됩니다.
			 * Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			isForTest?: boolean,
			/** 사용자 정의 속성 */
			userDefinedProperties?: PlatformUserDefinedPropertyKeyValue[],
			/**
			 * 생성할 취소 정산건 아이디
			 *
			 * 명시하지 않으면 id 가 임의로 생성됩니다.
			 */
			id?: string,
		}
	) => Promise<CreateOrderCancelTransferResponse>
	/**
	 * 주문 정산건 생성
	 *
	 * 성공 응답으로 생성된 주문 정산건 객체가 반환됩니다.
	 *
	 * @throws {@link CreatePlatformOrderTransferError}
	 */
	createPlatformOrderTransfer: (
		options: {
			/**
			 * 테스트 모드 여부
			 *
			 * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			test?: boolean,
			/** 파트너 아이디 */
			partnerId: string,
			/**
			 * 계약 아이디
			 *
			 * 기본값은 파트너의 기본 계약 아이디 입니다.
			 */
			contractId?: string,
			/** 메모 */
			memo?: string,
			/** 결제 아이디 */
			paymentId: string,
			/** 주문 정보 */
			orderDetail: CreatePlatformOrderTransferBodyOrderDetail,
			/**
			 * 주문 면세 금액
			 *
			 * 주문 항목과 면세 금액을 같이 전달하시면 최종 면세 금액은 주문 항목의 면세 금액이 아닌 전달해주신 면세 금액으로 적용됩니다.
			 * (int64)
			 */
			taxFreeAmount?: number,
			/**
			 * 정산 시작일
			 *
			 * 기본값은 결제 일시 입니다.
			 * (yyyy-MM-dd)
			 */
			settlementStartDate?: string,
			/**
			 * 정산일
			 *
			 * 날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
			 * (yyyy-MM-dd)
			 */
			settlementDate?: string,
			/** 할인 정보 */
			discounts: CreatePlatformOrderTransferBodyDiscount[],
			/** 추가 수수료 정보 */
			additionalFees: CreatePlatformOrderTransferBodyAdditionalFee[],
			/**
			 * 외부 결제 상세 정보
			 *
			 * 해당 정보가 존재하는 경우 외부 결제 정산건 으로 등록되고, 존재하지않은 경우 포트원 결제 정산건으로 등록됩니다.
			 */
			externalPaymentDetail?: CreatePlatformOrderTransferBodyExternalPaymentDetail,
			/**
			 * 테스트 모드 여부
			 *
			 * Query Parameter의 test에 값이 제공된 경우 Query Parameter의 test를 사용하고 해당 값은 무시됩니다.
			 * Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			isForTest?: boolean,
			/** 정산 파라미터 (실험기능) */
			parameters?: TransferParameters,
			/** 사용자 정의 속성 */
			userDefinedProperties?: PlatformUserDefinedPropertyKeyValue[],
			/**
			 * 생성할 정산건 아이디
			 *
			 * 명시하지 않으면 id 가 임의로 생성됩니다.
			 */
			id?: string,
		}
	) => Promise<CreateOrderTransferResponse>
	/**
	 * 정산건 조회
	 *
	 * 정산건을 조회합니다.
	 *
	 * @throws {@link GetPlatformTransferError}
	 */
	getPlatformTransfer: (
		options: {
			/** 조회하고 싶은 정산건 아이디 */
			id: string,
			/**
			 * 테스트 모드 여부
			 *
			 * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			test?: boolean,
		}
	) => Promise<PlatformTransfer>
	/**
	 * 정산건 삭제
	 *
	 * scheduled, in_process 상태의 정산건만 삭제가능합니다.
	 *
	 * @throws {@link DeletePlatformTransferError}
	 */
	deletePlatformTransfer: (
		options: {
			/** 정산건 아이디 */
			id: string,
			/**
			 * 테스트 모드 여부
			 *
			 * 테스트 모드 여부를 결정합니다. true 이면 테스트 모드로 실행됩니다. Request Body에도 isForTest가 있을 수 있으나, 둘 다 제공되면 Query Parameter의 test 값을 사용하고, Request Body의 isForTest는 무시됩니다. Query Parameter의 test와 Request Body의 isForTest에 모두 값이 제공되지 않으면 기본값인 false로 적용됩니다.
			 */
			test?: boolean,
		}
	) => Promise<DeletePlatformTransferResponse>
}
export class DownloadPlatformTransferSheetError extends TransferError {
	declare readonly data: InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, DownloadPlatformTransferSheetError.prototype)
		this.name = "DownloadPlatformTransferSheetError"
	}
}
export class GetPlatformTransferSummariesError extends TransferError {
	declare readonly data: ForbiddenError | InvalidRequestError | PlatformNotEnabledError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | PlatformNotEnabledError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetPlatformTransferSummariesError.prototype)
		this.name = "GetPlatformTransferSummariesError"
	}
}
export class CreatePlatformManualTransferError extends TransferError {
	declare readonly data: ForbiddenError | InvalidRequestError | PlatformCurrencyNotSupportedError | PlatformNegativeAmountNotAllowedError | PlatformNotEnabledError | PlatformPartnerNotFoundError | PlatformTransferIdAlreadyUsedError | PlatformUserDefinedPropertyNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | PlatformCurrencyNotSupportedError | PlatformNegativeAmountNotAllowedError | PlatformNotEnabledError | PlatformPartnerNotFoundError | PlatformTransferIdAlreadyUsedError | PlatformUserDefinedPropertyNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreatePlatformManualTransferError.prototype)
		this.name = "CreatePlatformManualTransferError"
	}
}
export class CreatePlatformOrderCancelTransferError extends TransferError {
	declare readonly data: ForbiddenError | InvalidRequestError | PlatformCancellableAmountExceededError | PlatformCancellableDiscountAmountExceededError | PlatformCancellableDiscountTaxFreeAmountExceededError | PlatformCancellableProductQuantityExceededError | PlatformCancellationAndPaymentTypeMismatchedError | PlatformCancellationNotFoundError | PlatformCannotSpecifyTransferError | PlatformDiscountSharePolicyIdDuplicatedError | PlatformNotEnabledError | PlatformOrderDetailMismatchedError | PlatformOrderTransferAlreadyCancelledError | PlatformPaymentNotFoundError | PlatformProductIdDuplicatedError | PlatformProductIdNotFoundError | PlatformSettlementAmountExceededError | PlatformSettlementCancelAmountExceededPortOneCancelError | PlatformSettlementDateEarlierThanSettlementStartDateError | PlatformTransferAlreadyExistsError | PlatformTransferDiscountSharePolicyNotFoundError | PlatformTransferIdAlreadyUsedError | PlatformTransferNotFoundError | PlatformUserDefinedPropertyNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | PlatformCancellableAmountExceededError | PlatformCancellableDiscountAmountExceededError | PlatformCancellableDiscountTaxFreeAmountExceededError | PlatformCancellableProductQuantityExceededError | PlatformCancellationAndPaymentTypeMismatchedError | PlatformCancellationNotFoundError | PlatformCannotSpecifyTransferError | PlatformDiscountSharePolicyIdDuplicatedError | PlatformNotEnabledError | PlatformOrderDetailMismatchedError | PlatformOrderTransferAlreadyCancelledError | PlatformPaymentNotFoundError | PlatformProductIdDuplicatedError | PlatformProductIdNotFoundError | PlatformSettlementAmountExceededError | PlatformSettlementCancelAmountExceededPortOneCancelError | PlatformSettlementDateEarlierThanSettlementStartDateError | PlatformTransferAlreadyExistsError | PlatformTransferDiscountSharePolicyNotFoundError | PlatformTransferIdAlreadyUsedError | PlatformTransferNotFoundError | PlatformUserDefinedPropertyNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreatePlatformOrderCancelTransferError.prototype)
		this.name = "CreatePlatformOrderCancelTransferError"
	}
}
export class CreatePlatformOrderTransferError extends TransferError {
	declare readonly data: ForbiddenError | InvalidRequestError | PlatformAdditionalFeePoliciesNotFoundError | PlatformAdditionalFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError | PlatformContractNotFoundError | PlatformContractPlatformFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError | PlatformCurrencyNotSupportedError | PlatformDiscountSharePoliciesNotFoundError | PlatformNotEnabledError | PlatformPartnerNotFoundError | PlatformPaymentNotFoundError | PlatformProductIdDuplicatedError | PlatformSettlementAmountExceededError | PlatformSettlementDateEarlierThanSettlementStartDateError | PlatformSettlementParameterNotFoundError | PlatformSettlementPaymentAmountExceededPortOnePaymentError | PlatformSettlementSupplyWithVatAmountExceededPortOnePaymentError | PlatformSettlementTaxFreeAmountExceededPortOnePaymentError | PlatformTransferAlreadyExistsError | PlatformTransferIdAlreadyUsedError | PlatformUserDefinedPropertyNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | PlatformAdditionalFeePoliciesNotFoundError | PlatformAdditionalFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError | PlatformContractNotFoundError | PlatformContractPlatformFixedAmountFeeCurrencyAndSettlementCurrencyMismatchedError | PlatformCurrencyNotSupportedError | PlatformDiscountSharePoliciesNotFoundError | PlatformNotEnabledError | PlatformPartnerNotFoundError | PlatformPaymentNotFoundError | PlatformProductIdDuplicatedError | PlatformSettlementAmountExceededError | PlatformSettlementDateEarlierThanSettlementStartDateError | PlatformSettlementParameterNotFoundError | PlatformSettlementPaymentAmountExceededPortOnePaymentError | PlatformSettlementSupplyWithVatAmountExceededPortOnePaymentError | PlatformSettlementTaxFreeAmountExceededPortOnePaymentError | PlatformTransferAlreadyExistsError | PlatformTransferIdAlreadyUsedError | PlatformUserDefinedPropertyNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreatePlatformOrderTransferError.prototype)
		this.name = "CreatePlatformOrderTransferError"
	}
}
export class GetPlatformTransferError extends TransferError {
	declare readonly data: ForbiddenError | InvalidRequestError | PlatformNotEnabledError | PlatformTransferNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | PlatformNotEnabledError | PlatformTransferNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetPlatformTransferError.prototype)
		this.name = "GetPlatformTransferError"
	}
}
export class DeletePlatformTransferError extends TransferError {
	declare readonly data: ForbiddenError | InvalidRequestError | PlatformCancelOrderTransfersExistsError | PlatformNotEnabledError | PlatformTransferNonDeletableStatusError | PlatformTransferNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | PlatformCancelOrderTransfersExistsError | PlatformNotEnabledError | PlatformTransferNonDeletableStatusError | PlatformTransferNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, DeletePlatformTransferError.prototype)
		this.name = "DeletePlatformTransferError"
	}
}
