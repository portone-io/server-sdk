/** 지정한 회차만큼 적용 */
export type SubscriptionDiscountDurationCycles = {
	/** 구독 할인 지속 방식 */
	type: "CYCLES"
	/**
	 * 적용 회차 수
	 * (int32)
	 */
	count: number
}
