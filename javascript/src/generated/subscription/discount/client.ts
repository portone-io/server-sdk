import { DiscountError } from "./DiscountError"
import type { Unrecognized } from "./../../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../../client"
import type { ArchiveSubscriptionDiscountResponse } from "../../../generated/subscription/discount/ArchiveSubscriptionDiscountResponse"
import type { CreateSubscriptionDiscountResponse } from "../../../generated/subscription/discount/CreateSubscriptionDiscountResponse"
import type { Currency } from "../../../generated/common/Currency"
import type { ForbiddenError } from "../../../generated/common/ForbiddenError"
import type { GetSubscriptionDiscountResponse } from "../../../generated/subscription/discount/GetSubscriptionDiscountResponse"
import type { GetSubscriptionDiscountsResponse } from "../../../generated/subscription/discount/GetSubscriptionDiscountsResponse"
import type { InvalidRequestError } from "../../../generated/common/InvalidRequestError"
import type { PageInput } from "../../../generated/common/PageInput"
import type { SubscriptionDiscountAlreadyExistsError } from "../../../generated/subscription/discount/SubscriptionDiscountAlreadyExistsError"
import type { SubscriptionDiscountNotFoundError } from "../../../generated/common/SubscriptionDiscountNotFoundError"
import type { SubscriptionDiscountType } from "../../../generated/common/SubscriptionDiscountType"
import type { UnarchiveSubscriptionDiscountResponse } from "../../../generated/subscription/discount/UnarchiveSubscriptionDiscountResponse"
import type { UnauthorizedError } from "../../../generated/common/UnauthorizedError"
import type { UpdateSubscriptionDiscountResponse } from "../../../generated/subscription/discount/UpdateSubscriptionDiscountResponse"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function DiscountClient(init: PortOneClientInit): DiscountClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		getSubscriptionDiscounts: async (
			options: {
				storeId?: string,
				page: PageInput,
				archived?: boolean,
			}
		): Promise<GetSubscriptionDiscountsResponse> => {
			const {
				storeId,
				page,
				archived,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				page,
				archived,
			})
			const query = [
				["requestBody", requestBody],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/discounts?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionDiscountsError(await response.json())
			}
			return response.json()
		},
		createSubscriptionDiscount: async (
			options: {
				storeId?: string,
				id?: string,
				name: string,
				type: SubscriptionDiscountType,
				value: number,
				currency?: Currency,
				redeemBy?: string,
			}
		): Promise<CreateSubscriptionDiscountResponse> => {
			const {
				storeId,
				id,
				name,
				type,
				value,
				currency,
				redeemBy,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				id,
				name,
				type,
				value,
				currency,
				redeemBy,
			})
			const response = await fetch(
				new URL("/discounts", baseUrl),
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
				throw new CreateSubscriptionDiscountError(await response.json())
			}
			return response.json()
		},
		getSubscriptionDiscount: async (
			options: {
				discountId: string,
				storeId?: string,
			}
		): Promise<GetSubscriptionDiscountResponse> => {
			const {
				discountId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/discounts/${encodePathParameter(discountId)}?${query}`, baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSubscriptionDiscountError(await response.json())
			}
			return response.json()
		},
		updateSubscriptionDiscount: async (
			options: {
				discountId: string,
				storeId?: string,
				name?: string,
			}
		): Promise<UpdateSubscriptionDiscountResponse> => {
			const {
				discountId,
				storeId,
				name,
			} = options
			const requestBody = JSON.stringify({
				storeId: storeId ?? init.storeId,
				name,
			})
			const response = await fetch(
				new URL(`/discounts/${encodePathParameter(discountId)}`, baseUrl),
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
				throw new UpdateSubscriptionDiscountError(await response.json())
			}
			return response.json()
		},
		archiveSubscriptionDiscount: async (
			options: {
				discountId: string,
				storeId?: string,
			}
		): Promise<ArchiveSubscriptionDiscountResponse> => {
			const {
				discountId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/discounts/${encodePathParameter(discountId)}/archive?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new ArchiveSubscriptionDiscountError(await response.json())
			}
			return response.json()
		},
		unarchiveSubscriptionDiscount: async (
			options: {
				discountId: string,
				storeId?: string,
			}
		): Promise<UnarchiveSubscriptionDiscountResponse> => {
			const {
				discountId,
				storeId,
			} = options
			const query = [
				["storeId", storeId ?? init.storeId],
			]
				.flatMap(([key, value]) => value == null ? [] : `${key}=${encodeURIComponent(value)}`)
				.join("&")
			const response = await fetch(
				new URL(`/discounts/${encodePathParameter(discountId)}/unarchive?${query}`, baseUrl),
				{
					method: "POST",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new UnarchiveSubscriptionDiscountError(await response.json())
			}
			return response.json()
		},
	}
}
export type DiscountClient = {
	/**
	 * 구독 할인 다건 조회
	 *
	 * 조건에 맞는 구독 할인 리스트를 조회합니다.
	 *
	 * @throws {@link GetSubscriptionDiscountsError}
	 */
	getSubscriptionDiscounts: (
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
			 * 보관한 할인 포함 여부
			 *
			 * 미입력이거나 true면 보관한 할인도 포함해 조회하고, false면 보관하지 않은 할인만 조회합니다.
			 */
			archived?: boolean,
		}
	) => Promise<GetSubscriptionDiscountsResponse>
	/**
	 * 구독 할인 생성
	 *
	 * 구독에 붙여 인보이스 금액을 깎는 할인을 생성합니다.
	 *
	 * @throws {@link CreateSubscriptionDiscountError}
	 */
	createSubscriptionDiscount: (
		options: {
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/**
			 * 할인 아이디
			 *
			 * 미입력 시 자동 생성됩니다.
			 */
			id?: string,
			/** 할인명 */
			name: string,
			/** 할인 유형 */
			type: SubscriptionDiscountType,
			/**
			 * 할인 값
			 *
			 * 정률은 1~100, 정액은 금액입니다.
			 * (int64)
			 */
			value: number,
			/**
			 * 통화
			 *
			 * 정액 할인에만 입력합니다. KRW, USD, JPY만 지원합니다.
			 */
			currency?: Currency,
			/**
			 * 적용 마감일
			 *
			 * 날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
			 * (yyyy-MM-dd)
			 */
			redeemBy?: string,
		}
	) => Promise<CreateSubscriptionDiscountResponse>
	/**
	 * 구독 할인 조회
	 *
	 * 주어진 아이디로 구독 할인을 조회합니다. 보관된 할인도 조회됩니다.
	 *
	 * @throws {@link GetSubscriptionDiscountError}
	 */
	getSubscriptionDiscount: (
		options: {
			/** 구독 할인 아이디 */
			discountId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<GetSubscriptionDiscountResponse>
	/**
	 * 구독 할인 수정
	 *
	 * 구독 할인의 이름을 수정합니다. 적용 마감일이 지난 할인도 이름은 바꿀 수 있습니다. 할인 조건과 적용 마감일은 생성 후 바꿀 수 없으므로 바꾸려면 새 할인을 만들어야 합니다.
	 *
	 * @throws {@link UpdateSubscriptionDiscountError}
	 */
	updateSubscriptionDiscount: (
		options: {
			/** 구독 할인 아이디 */
			discountId: string,
			/**
			 * 상점 아이디
			 *
			 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
			 */
			storeId?: string,
			/** 할인명 */
			name?: string,
		}
	) => Promise<UpdateSubscriptionDiscountResponse>
	/**
	 * 구독 할인 보관
	 *
	 * 구독 할인을 보관합니다. 보관된 할인은 새로 붙일 수 없고, 이미 붙은 구독에서는 잔여 회차까지 적용됩니다.
	 *
	 * @throws {@link ArchiveSubscriptionDiscountError}
	 */
	archiveSubscriptionDiscount: (
		options: {
			/** 구독 할인 아이디 */
			discountId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<ArchiveSubscriptionDiscountResponse>
	/**
	 * 구독 할인 보관 해제
	 *
	 * 보관된 구독 할인의 보관을 해제해 다시 구독에 붙일 수 있게 합니다.
	 *
	 * @throws {@link UnarchiveSubscriptionDiscountError}
	 */
	unarchiveSubscriptionDiscount: (
		options: {
			/** 구독 할인 아이디 */
			discountId: string,
			/** 상점 아이디 */
			storeId?: string,
		}
	) => Promise<UnarchiveSubscriptionDiscountResponse>
}
export class GetSubscriptionDiscountsError extends DiscountError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionDiscountsError.prototype)
		this.name = "GetSubscriptionDiscountsError"
	}
}
export class CreateSubscriptionDiscountError extends DiscountError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionDiscountAlreadyExistsError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionDiscountAlreadyExistsError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, CreateSubscriptionDiscountError.prototype)
		this.name = "CreateSubscriptionDiscountError"
	}
}
export class GetSubscriptionDiscountError extends DiscountError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSubscriptionDiscountError.prototype)
		this.name = "GetSubscriptionDiscountError"
	}
}
export class UpdateSubscriptionDiscountError extends DiscountError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, UpdateSubscriptionDiscountError.prototype)
		this.name = "UpdateSubscriptionDiscountError"
	}
}
export class ArchiveSubscriptionDiscountError extends DiscountError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, ArchiveSubscriptionDiscountError.prototype)
		this.name = "ArchiveSubscriptionDiscountError"
	}
}
export class UnarchiveSubscriptionDiscountError extends DiscountError {
	declare readonly data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | SubscriptionDiscountNotFoundError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, UnarchiveSubscriptionDiscountError.prototype)
		this.name = "UnarchiveSubscriptionDiscountError"
	}
}
