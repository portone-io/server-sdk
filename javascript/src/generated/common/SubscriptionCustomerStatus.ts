/** 구독 고객 상태 */
export type SubscriptionCustomerStatus =
	/** 활성 */
	| "ACTIVE"
	/**
	 * 휴면
	 *
	 * 휴면 고객의 구독은 결제일이 와도 새 인보이스를 만들지 않습니다. 이미 만들어진 인보이스와 수동 청구·재시도는 그대로입니다.
	 */
	| "DORMANT"
	| string & {}
