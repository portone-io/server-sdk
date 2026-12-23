/** 구독 인보이스 상태 */
export type SubscriptionInvoiceStatus =
	/**
	 * 결제 결과 대기 중
	 *
	 * 결제 요청은 보냈으나 결과를 받지 못한 상태입니다. 잠시 뒤 완료나 실패로 정리됩니다.
	 */
	| "PENDING"
	/** 결제 완료 */
	| "PAID"
	/** 결제 실패 */
	| "FAILED"
	/** 취소됨 */
	| "CANCELED"
	/** 수동 완납 처리됨 */
	| "PAID_MANUALLY"
	| string & {}
