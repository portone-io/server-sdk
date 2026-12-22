import type { SubscriptionInvoiceSettlementMethod } from "./../common/SubscriptionInvoiceSettlementMethod"
/** 구독 인보이스 수동 완납 정보 */
export type SubscriptionInvoiceSettlement = {
	/** 완납 방법 */
	method: SubscriptionInvoiceSettlementMethod
	/** 입금자명 */
	depositorName?: string
}
