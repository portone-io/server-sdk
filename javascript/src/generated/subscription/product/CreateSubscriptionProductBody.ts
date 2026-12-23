import type { Currency } from "./../../common/Currency"
import type { Map_String } from "./../../common/Map_String"
import type { SubscriptionInterval } from "./../../common/SubscriptionInterval"
import type { SubscriptionProductPricingType } from "./../../subscription/product/SubscriptionProductPricingType"
import type { SubscriptionProductTaxType } from "./../../common/SubscriptionProductTaxType"
/** 구독 상품 생성 입력 정보 */
export type CreateSubscriptionProductBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/**
	 * 상품 아이디
	 *
	 * 미입력 시 자동 생성됩니다.
	 */
	id?: string
	/** 상품명 */
	name: string
	/** 상품 설명 */
	description?: string
	/** 과금 유형 */
	pricingType: SubscriptionProductPricingType
	/**
	 * 청구 주기
	 *
	 * 정기 과금 상품에만 입력합니다.
	 */
	interval?: SubscriptionInterval
	/**
	 * 상품 가격
	 * (int64)
	 */
	amount: number
	/**
	 * 통화
	 *
	 * KRW, USD, JPY만 지원합니다.
	 */
	currency: Currency
	/**
	 * 과세 구분
	 *
	 * 미입력 시 과세입니다.
	 */
	taxType?: SubscriptionProductTaxType
	/** 사용자 정의 데이터 */
	metadata?: Map_String
}
