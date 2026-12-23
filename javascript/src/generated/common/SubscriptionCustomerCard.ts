/** 구독 고객 카드 정보 */
export type SubscriptionCustomerCard = {
	/** 카드사 이름 */
	issuerName?: string
	/**
	 * 카드 번호
	 *
	 * 결제사가 준 마스킹된 번호입니다.
	 */
	number?: string
}
