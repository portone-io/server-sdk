import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
/** 구독 인보이스 수동 완납 성공 응답 */
export type SettleSubscriptionInvoiceResponse = {
	/** 반영된 인보이스 */
	invoice: SubscriptionInvoice
}
