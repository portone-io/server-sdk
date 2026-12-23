import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
/** 구독 인보이스 재생성 성공 응답 */
export type RegenerateSubscriptionInvoiceResponse = {
	/** 새로 만들어진 인보이스 */
	invoice: SubscriptionInvoice
}
