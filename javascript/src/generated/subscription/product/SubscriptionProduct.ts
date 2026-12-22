import type { Currency } from "./../../common/Currency"
import type { Map_String } from "./../../common/Map_String"
import type { SubscriptionInterval } from "./../../common/SubscriptionInterval"
import type { SubscriptionProductPricingType } from "./../../subscription/product/SubscriptionProductPricingType"
import type { SubscriptionProductTaxType } from "./../../common/SubscriptionProductTaxType"
/** 구독 상품 */
export type SubscriptionProduct = {
	/**
	 * 상품 아이디
	 *
	 * 고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
	 */
	id: string
	/** 상품명 */
	name: string
	/** 상품 설명 */
	description?: string
	/** 과금 유형 */
	pricingType: SubscriptionProductPricingType
	/**
	 * 청구 주기
	 *
	 * 정기 과금 상품에만 존재합니다.
	 */
	interval?: SubscriptionInterval
	/**
	 * 상품 가격
	 * (int64)
	 */
	amount: number
	/** 통화 */
	currency: Currency
	/**
	 * 과세 구분
	 *
	 * 변경하면 이후에 생성되는 인보이스부터 반영됩니다.
	 */
	taxType: SubscriptionProductTaxType
	/**
	 * 청구 중지 여부
	 *
	 * 청구가 중지된 상품이 담긴 구독은 해당 회차를 청구하지 않습니다.
	 */
	billingPaused: boolean
	/**
	 * 보관 여부
	 *
	 * 보관된 상품은 새 구독에 담을 수 없고, 기존 구독의 청구는 유지됩니다.
	 */
	archived: boolean
	/**
	 * 활성 구독 수
	 *
	 * 이 상품이 담긴 활성 상태 구독의 수입니다.
	 * (int64)
	 */
	activeSubscriptionCount: number
	/** 사용자 정의 데이터 */
	metadata: Map_String
	/**
	 * 생성 시각
	 * (RFC 3339 date-time)
	 */
	createdAt: string
	/**
	 * 수정 시각
	 * (RFC 3339 date-time)
	 */
	updatedAt: string
}
