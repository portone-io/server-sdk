import { ProductError } from "./ProductError"
import type { Unrecognized } from "./../../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../../client"
import type { ArchiveSubscriptionProductResponse } from "../../../generated/subscription/product/ArchiveSubscriptionProductResponse"
import type { CreateSubscriptionProductResponse } from "../../../generated/subscription/product/CreateSubscriptionProductResponse"
import type { Currency } from "../../../generated/common/Currency"
import type { ForbiddenError } from "../../../generated/common/ForbiddenError"
import type { GetSubscriptionProductResponse } from "../../../generated/subscription/product/GetSubscriptionProductResponse"
import type { GetSubscriptionProductsResponse } from "../../../generated/subscription/product/GetSubscriptionProductsResponse"
import type { InvalidRequestError } from "../../../generated/common/InvalidRequestError"
import type { Map_String } from "../../../generated/common/Map_String"
import type { PageInput } from "../../../generated/common/PageInput"
import type { PauseSubscriptionProductBillingResponse } from "../../../generated/subscription/product/PauseSubscriptionProductBillingResponse"
import type { ResumeSubscriptionProductBillingResponse } from "../../../generated/subscription/product/ResumeSubscriptionProductBillingResponse"
import type { SortOrder } from "../../../generated/common/SortOrder"
import type { SubscriptionInterval } from "../../../generated/common/SubscriptionInterval"
import type { SubscriptionProductAlreadyExistsError } from "../../../generated/subscription/product/SubscriptionProductAlreadyExistsError"
import type { SubscriptionProductArchivedError } from "../../../generated/common/SubscriptionProductArchivedError"
import type { SubscriptionProductNotFoundError } from "../../../generated/common/SubscriptionProductNotFoundError"
import type { SubscriptionProductPricingType } from "../../../generated/subscription/product/SubscriptionProductPricingType"
import type { SubscriptionProductSortBy } from "../../../generated/subscription/product/SubscriptionProductSortBy"
import type { SubscriptionProductTaxType } from "../../../generated/common/SubscriptionProductTaxType"
import type { UnarchiveSubscriptionProductResponse } from "../../../generated/subscription/product/UnarchiveSubscriptionProductResponse"
import type { UnauthorizedError } from "../../../generated/common/UnauthorizedError"
import type { UpdateSubscriptionProductResponse } from "../../../generated/subscription/product/UpdateSubscriptionProductResponse"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function ProductClient(init: PortOneClientInit): ProductClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		getSubscriptionProducts: async (
			options: {
				storeId?: string,
				page: PageInput,
				archived?: boolean,
				archivedOnly?: boolean,
				pricingTypes?: SubscriptionProductPricingType[],
				taxTypes?: SubscriptionProductTaxType[],
				billingPaused?: boolean,
				metadata?: Map_String,
				sortBy?: SubscriptionProductSortBy,
				sortOrder?: SortOrder,
			}
		): Promise<GetSubscriptionProductsResponse> => {
			const {
				storeId,
				page,
				archived,
				archivedOnly,
				pricingTypes,
				taxTypes,
				billingPaused,
				metadata,
				sortBy,
				sortOrder,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
				archived,
				archivedOnly,
				pricingTypes,
				taxTypes,
				billingPaused,
				metadata,
				sortBy,
				sortOrder,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/products?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionProductsError(await response.json())
			}
			return response.json()
		},
		createSubscriptionProduct: async (
			options: {
				storeId?: string,
				id?: string,
				name: string,
				description?: string,
				pricingType: SubscriptionProductPricingType,
				interval?: SubscriptionInterval,
				amount: number,
				currency: Currency,
				taxType?: SubscriptionProductTaxType,
				metadata?: Map_String,
			}
		): Promise<CreateSubscriptionProductResponse> => {
			const {
				storeId,
				id,
				name,
				description,
				pricingType,
				interval,
				amount,
				currency,
				taxType,
				metadata,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				id,
				name,
				description,
				pricingType,
				interval,
				amount,
				currency,
				taxType,
				metadata,
			})
			const response = await fetch(
				new URL("/products", baseUrl),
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
				throw new CreateSubscriptionProductError(await response.json())
			}
			return response.json()
		},
		getSubscriptionProduct: async (
			options: {
				productId: string,
				storeId?: string,
			}
		): Promise<GetSubscriptionProductResponse> => {
			const {
				productId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/products/${encodePathParameter(productId)}?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionProductError(await response.json())
			}
			return response.json()
		},
		updateSubscriptionProduct: async (
			options: {
				productId: string,
				storeId?: string,
				name?: string,
				description?: string,
				amount?: number,
				taxType?: SubscriptionProductTaxType,
				metadata?: Map_String,
			}
		): Promise<UpdateSubscriptionProductResponse> => {
			const {
				productId,
				storeId,
				name,
				description,
				amount,
				taxType,
				metadata,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				name,
				description,
				amount,
				taxType,
				metadata,
			})
			const response = await fetch(
				new URL(`/products/${encodePathParameter(productId)}`, baseUrl),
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
				throw new UpdateSubscriptionProductError(await response.json())
			}
			return response.json()
		},
		archiveSubscriptionProduct: async (
			options: {
				productId: string,
				storeId?: string,
			}
		): Promise<ArchiveSubscriptionProductResponse> => {
			const {
				productId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/products/${encodePathParameter(productId)}/archive?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new ArchiveSubscriptionProductError(await response.json())
			}
			return response.json()
		},
		pauseSubscriptionProductBilling: async (
			options: {
				productId: string,
				storeId?: string,
			}
		): Promise<PauseSubscriptionProductBillingResponse> => {
			const {
				productId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/products/${encodePathParameter(productId)}/pause-billing?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new PauseSubscriptionProductBillingError(await response.json())
			}
			return response.json()
		},
		resumeSubscriptionProductBilling: async (
			options: {
				productId: string,
				storeId?: string,
			}
		): Promise<ResumeSubscriptionProductBillingResponse> => {
			const {
				productId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/products/${encodePathParameter(productId)}/resume-billing?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new ResumeSubscriptionProductBillingError(await response.json())
			}
			return response.json()
		},
		unarchiveSubscriptionProduct: async (
			options: {
				productId: string,
				storeId?: string,
			}
		): Promise<UnarchiveSubscriptionProductResponse> => {
			const {
				productId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/products/${encodePathParameter(productId)}/unarchive?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new UnarchiveSubscriptionProductError(await response.json())
			}
			return response.json()
		},
	}
}
export type ProductClient = {
	/**
	 * 구독 상품 다건 조회
	 *
	 * 조건에 맞는 구독 상품 리스트를 조회합니다.
	 *
	 * @throws {@link GetSubscriptionProductsError}
	 */
	getSubscriptionProducts: (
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
			 * 보관한 상품 포함 여부
			 *
			 * 미입력이거나 true면 보관한 상품도 포함해 조회하고, false면 보관하지 않은 상품만 조회합니다.
			 */
			archived?: boolean,
			/**
			 * 보관한 상품만 조회 여부
			 *
			 * true면 보관한 상품만 조회하며, 보관한 상품 포함 여부 입력은 무시합니다.
			 */
			archivedOnly?: boolean,
			/**
			 * 과금 유형 리스트
			 *
			 * 미입력 시 모든 과금 유형을 조회합니다.
			 */
			pricingTypes?: SubscriptionProductPricingType[],
			/**
			 * 과세 구분 리스트
			 *
			 * 미입력 시 모든 과세 구분을 조회합니다.
			 */
			taxTypes?: SubscriptionProductTaxType[],
			/**
			 * 청구 중지 여부
			 *
			 * true면 청구가 중지된 상품만, false면 청구 중인 상품만 조회합니다. 미입력 시 모두 조회합니다.
			 */
			billingPaused?: boolean,
			/**
			 * 사용자 정의 데이터
			 *
			 * 입력한 key-value가 모두 일치하는 상품만 조회합니다.
			 */
			metadata?: Map_String,
			/**
			 * 정렬 기준
			 *
			 * 미입력 시 생성 일시입니다. 값이 같은 상품은 생성 일시 내림차순으로 정렬합니다.
			 */
			sortBy?: SubscriptionProductSortBy,
			/**
			 * 정렬 방향
			 *
			 * 미입력 시 내림차순입니다.
			 */
			sortOrder?: SortOrder,
		}
	) => Promise<GetSubscriptionProductsResponse>
	/**
	 * 구독 상품 생성
	 *
	 * 구독 결제에 사용할 상품을 생성합니다.
	 *
	 * @throws {@link CreateSubscriptionProductError}
	 */
	createSubscriptionProduct: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 상품 아이디
			 *
			 * 미입력 시 자동 생성됩니다.
			 */
			id?: string,
			/** 상품명 */
			name: string,
			/** 상품 설명 */
			description?: string,
			/** 과금 유형 */
			pricingType: SubscriptionProductPricingType,
			/**
			 * 청구 주기
			 *
			 * 정기 과금 상품에만 입력합니다.
			 */
			interval?: SubscriptionInterval,
			/**
			 * 상품 가격
			 * (int64)
			 */
			amount: number,
			/**
			 * 통화
			 *
			 * KRW, USD, JPY만 지원합니다.
			 */
			currency: Currency,
			/**
			 * 과세 구분
			 *
			 * 미입력 시 과세입니다.
			 */
			taxType?: SubscriptionProductTaxType,
			/** 사용자 정의 데이터 */
			metadata?: Map_String,
		}
	) => Promise<CreateSubscriptionProductResponse>
	/**
	 * 구독 상품 조회
	 *
	 * 주어진 아이디로 구독 상품을 조회합니다.
	 *
	 * @throws {@link GetSubscriptionProductError}
	 */
	getSubscriptionProduct: (
		options: {
			/** 구독 상품 아이디 */
			productId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<GetSubscriptionProductResponse>
	/**
	 * 구독 상품 수정
	 *
	 * 구독 상품을 수정합니다. 입력하지 않은 필드는 기존 값을 유지하며, 보관된 상품은 수정할 수 없습니다.
	 *
	 * @throws {@link UpdateSubscriptionProductError}
	 */
	updateSubscriptionProduct: (
		options: {
			/** 구독 상품 아이디 */
			productId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 상품명 */
			name?: string,
			/**
			 * 상품 설명
			 *
			 * null을 보내면 지웁니다.
			 */
			description?: string,
			/**
			 * 상품 가격
			 * (int64)
			 */
			amount?: number,
			/**
			 * 과세 구분
			 *
			 * 변경하면 이후에 생성되는 인보이스부터 반영됩니다.
			 */
			taxType?: SubscriptionProductTaxType,
			/**
			 * 사용자 정의 데이터
			 *
			 * 입력한 값으로 전체를 교체합니다. null을 보내도 무시됩니다.
			 */
			metadata?: Map_String,
		}
	) => Promise<UpdateSubscriptionProductResponse>
	/**
	 * 구독 상품 보관
	 *
	 * 구독 상품을 보관합니다. 보관된 상품은 새 구독에 담을 수 없고, 기존 구독의 청구는 유지됩니다.
	 *
	 * @throws {@link ArchiveSubscriptionProductError}
	 */
	archiveSubscriptionProduct: (
		options: {
			/** 구독 상품 아이디 */
			productId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<ArchiveSubscriptionProductResponse>
	/**
	 * 구독 상품 청구 중지
	 *
	 * 구독 상품의 청구를 중지합니다. 이 상품이 담긴 구독은 해당 회차를 청구하지 않습니다.
	 *
	 * @throws {@link PauseSubscriptionProductBillingError}
	 */
	pauseSubscriptionProductBilling: (
		options: {
			/** 구독 상품 아이디 */
			productId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<PauseSubscriptionProductBillingResponse>
	/**
	 * 구독 상품 청구 재개
	 *
	 * 중지된 구독 상품의 청구를 다시 시작합니다.
	 *
	 * @throws {@link ResumeSubscriptionProductBillingError}
	 */
	resumeSubscriptionProductBilling: (
		options: {
			/** 구독 상품 아이디 */
			productId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<ResumeSubscriptionProductBillingResponse>
	/**
	 * 구독 상품 보관 해제
	 *
	 * 보관된 구독 상품의 보관을 해제해 다시 새 구독에 담을 수 있게 합니다.
	 *
	 * @throws {@link UnarchiveSubscriptionProductError}
	 */
	unarchiveSubscriptionProduct: (
		options: {
			/** 구독 상품 아이디 */
			productId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<UnarchiveSubscriptionProductResponse>
}
export class GetSubscriptionProductsError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionProductsError.prototype)
		this.name = "GetSubscriptionProductsError"
	}
}
export class CreateSubscriptionProductError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductAlreadyExistsError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionProductAlreadyExistsError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreateSubscriptionProductError.prototype)
		this.name = "CreateSubscriptionProductError"
	}
}
export class GetSubscriptionProductError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionProductError.prototype)
		this.name = "GetSubscriptionProductError"
	}
}
export class UpdateSubscriptionProductError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductArchivedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionProductArchivedError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, UpdateSubscriptionProductError.prototype)
		this.name = "UpdateSubscriptionProductError"
	}
}
export class ArchiveSubscriptionProductError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, ArchiveSubscriptionProductError.prototype)
		this.name = "ArchiveSubscriptionProductError"
	}
}
export class PauseSubscriptionProductBillingError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, PauseSubscriptionProductBillingError.prototype)
		this.name = "PauseSubscriptionProductBillingError"
	}
}
export class ResumeSubscriptionProductBillingError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, ResumeSubscriptionProductBillingError.prototype)
		this.name = "ResumeSubscriptionProductBillingError"
	}
}
export class UnarchiveSubscriptionProductError extends ProductError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionProductNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, UnarchiveSubscriptionProductError.prototype)
		this.name = "UnarchiveSubscriptionProductError"
	}
}
