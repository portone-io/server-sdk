import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
/** 구독 인보이스 수동 청구 성공 응답 */
export type CreateSubscriptionInvoiceResponse = {
	/** 생성된 인보이스 */
	invoice: SubscriptionInvoice
}
