import type { SubscriptionDiscountType } from "./../common/SubscriptionDiscountType"
/**
 * 구독 인보이스 할인 내역
 *
 * 인보이스 발행 시점의 할인 조건을 그대로 담습니다. 원본 할인이 이후에 바뀌어도 변하지 않습니다.
 */
export type SubscriptionInvoiceDiscountLine = {
	/** 할인 아이디 */
	discountId: string
	/** 할인명 */
	name: string
	/** 할인 유형 */
	type: SubscriptionDiscountType
	/**
	 * 할인 값
	 * (int64)
	 */
	value: number
	/**
	 * 적용 대상 상품 아이디
	 *
	 * 인보이스 전체에 적용된 할인이면 비어 있습니다.
	 */
	productIds: string[]
	/**
	 * 실제 깎인 금액
	 * (int64)
	 */
	discountAmount: number
}
