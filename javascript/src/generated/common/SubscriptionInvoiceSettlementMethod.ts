/** 구독 인보이스 수동 완납 방법 */
export type SubscriptionInvoiceSettlementMethod =
	/** 계좌 입금 확인 */
	| "BANK_TRANSFER"
	/** 현장 카드 결제 확인 */
	| "CARD"
	/**
	 * 기타
	 *
	 * 내용은 메모에 남깁니다.
	 */
	| "OTHER"
	| string & {}
