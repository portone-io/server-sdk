/** 계좌 */
export type SubscriptionCustomerEasyPayTransfer = {
	/** 구독 고객 간편결제 수단 */
	type: "TRANSFER"
	/**
	 * 은행 이름
	 *
	 * 이름을 알 수 없는 은행이면 없습니다.
	 */
	bankName?: string
}
