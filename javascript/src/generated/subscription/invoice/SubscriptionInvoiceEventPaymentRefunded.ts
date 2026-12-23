import type { SubscriptionInvoiceRefund } from "./../../common/SubscriptionInvoiceRefund"
/**
 * 결제 환불
 *
 * 결제 건이 취소됐습니다. 부분 취소마다 한 줄입니다.
 */
export type SubscriptionInvoiceEventPaymentRefunded = {
	/** 구독 인보이스 처리내역 내용 */
	type: "PAYMENT_REFUNDED"
	/** 환불 */
	refund: SubscriptionInvoiceRefund
}
