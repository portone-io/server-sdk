/** 구독 상품 정렬 기준 */
export type SubscriptionProductSortBy =
	/** 생성 일시 */
	| "CREATED_AT"
	/**
	 * 상품 가격
	 *
	 * 통화를 구분하지 않고 금액의 숫자로 비교합니다.
	 */
	| "AMOUNT"
	/** 활성 구독 수 */
	| "ACTIVE_SUBSCRIPTION_COUNT"
	| string & {}
