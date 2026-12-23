import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
/** 구독 인보이스 취소 성공 응답 */
export type CancelSubscriptionInvoiceResponse = {
	/** 반영된 인보이스 */
	invoice: SubscriptionInvoice
}
