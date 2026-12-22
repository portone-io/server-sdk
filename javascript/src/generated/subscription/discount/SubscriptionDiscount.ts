import type { Currency } from "./../../common/Currency"
import type { SubscriptionDiscountType } from "./../../common/SubscriptionDiscountType"
/**
 * 구독 할인
 *
 * 얼마를 깎는지만 정합니다. 무엇에 몇 회차 적용할지는 구독에 붙일 때 정합니다.
 */
export type SubscriptionDiscount = {
	/**
	 * 할인 아이디
	 *
	 * 고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
	 */
	id: string
	/**
	 * 할인명
	 *
	 * 인보이스와 화면에 표시됩니다.
	 */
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
	 * 정액 할인에만 존재합니다.
	 */
	currency?: Currency
	/**
	 * 적용 마감일
	 *
	 * 이 날이 지나면 구독에 새로 붙일 수 없습니다.
	 * (yyyy-MM-dd)
	 */
	redeemBy?: string
	/**
	 * 보관 여부
	 *
	 * 보관된 할인은 새로 붙일 수 없고, 이미 붙은 구독에서는 잔여 회차까지 적용됩니다.
	 */
	archived: boolean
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
