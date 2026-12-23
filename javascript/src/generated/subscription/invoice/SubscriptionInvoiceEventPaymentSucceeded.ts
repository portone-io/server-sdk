import type { SubscriptionInvoicePaymentAttempt } from "./../../subscription/invoice/SubscriptionInvoicePaymentAttempt"
/** 결제 승인 */
export type SubscriptionInvoiceEventPaymentSucceeded = {
	/** 구독 인보이스 처리내역 내용 */
	type: "PAYMENT_SUCCEEDED"
	/** 결제 시도 */
	attempt: SubscriptionInvoicePaymentAttempt
}
