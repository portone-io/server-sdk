import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
/** 구독 인보이스 결제 재시도 성공 응답 */
export type RetrySubscriptionInvoiceResponse = {
	/** 반영된 인보이스 */
	invoice: SubscriptionInvoice
}
