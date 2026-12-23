/**
 * 0원 완납
 *
 * 청구 금액이 0원이라 결제 없이 완납했습니다.
 */
export type SubscriptionInvoiceEventZeroAmountPaid = {
	/** 구독 인보이스 처리내역 내용 */
	type: "ZERO_AMOUNT_PAID"
}
