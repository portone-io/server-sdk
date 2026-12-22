import type { Currency } from "./../../common/Currency"
import type { SubscriptionDiscountType } from "./../../common/SubscriptionDiscountType"
/** 구독 할인 생성 입력 정보 */
export type CreateSubscriptionDiscountBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/**
	 * 할인 아이디
	 *
	 * 미입력 시 자동 생성됩니다.
	 */
	id?: string
	/** 할인명 */
	name: string
	/** 할인 유형 */
	type: SubscriptionDiscountType
	/**
	 * 할인 값
	 *
	 * 정률은 1~100, 정액은 금액입니다.
	 * (int64)
	 */
	value: number
	/**
	 * 통화
	 *
	 * 정액 할인에만 입력합니다. KRW, USD, JPY만 지원합니다.
	 */
	currency?: Currency
	/**
	 * 적용 마감일
	 *
	 * 날짜를 나타내는 문자열로, `yyyy-MM-dd` 형식을 따릅니다.
	 * (yyyy-MM-dd)
	 */
	redeemBy?: string
}
