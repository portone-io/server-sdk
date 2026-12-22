/**
 * 구독 인보이스 환불
 *
 * 결제 건이 결제취소 API·콘솔로 취소된 한 건입니다. 부분 취소마다 한 건씩 쌓입니다.
 */
export type SubscriptionInvoiceRefund = {
	/** 취소 아이디 */
	cancellationId: string
	/**
	 * 환불 금액
	 * (int64)
	 */
	amount: number
	/**
	 * 환불 시각
	 * (RFC 3339 date-time)
	 */
	refundedAt: string
	/** 취소 사유 */
	reason?: string
}
