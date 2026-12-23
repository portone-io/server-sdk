import type { SubscriptionInvoiceSettlementMethod } from "./../../common/SubscriptionInvoiceSettlementMethod"
/**
 * 수동 완납
 *
 * 처리내역 시각은 처리한 시각이고, 실제 입금 시각은 paidAt입니다.
 */
export type SubscriptionInvoiceEventSettledManually = {
	/** 구독 인보이스 처리내역 내용 */
	type: "SETTLED_MANUALLY"
	/** 완납 방법 */
	method: SubscriptionInvoiceSettlementMethod
	/**
	 * 입금 시각
	 * (RFC 3339 date-time)
	 */
	paidAt: string
	/** 입금자명 */
	depositorName?: string
}
