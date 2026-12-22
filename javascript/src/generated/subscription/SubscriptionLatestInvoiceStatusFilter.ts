/**
 * 구독의 마지막 인보이스 상태 조건
 *
 * 마지막 인보이스는 구독 등록을 기다리는 인보이스를 뺀 인보이스 중 청구 일시가 가장 늦은 것입니다. 기간 제한 없이 모든 인보이스에서 고릅니다.
 */
export type SubscriptionLatestInvoiceStatusFilter =
	/** 결제 결과 대기 중 */
	| "PENDING"
	/** 결제 완료 */
	| "PAID"
	/** 결제 실패 */
	| "FAILED"
	/** 취소됨 */
	| "CANCELED"
	/** 수동 완납 처리됨 */
	| "PAID_MANUALLY"
	/**
	 * 인보이스 없음
	 *
	 * 마지막 인보이스가 없는 구독입니다.
	 */
	| "NONE"
	| string & {}
