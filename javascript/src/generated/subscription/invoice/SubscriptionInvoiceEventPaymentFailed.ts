import type { SubscriptionInvoicePaymentAttempt } from "./../../subscription/invoice/SubscriptionInvoicePaymentAttempt"
import type { SubscriptionInvoicePaymentFailure } from "./../../common/SubscriptionInvoicePaymentFailure"
/** 결제 실패 */
export type SubscriptionInvoiceEventPaymentFailed = {
	/** 구독 인보이스 처리내역 내용 */
	type: "PAYMENT_FAILED"
	/** 결제 시도 */
	attempt: SubscriptionInvoicePaymentAttempt
	/** 실패 정보 */
	failure: SubscriptionInvoicePaymentFailure
}
