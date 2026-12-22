import type { SubscriptionInvoiceStatus } from "./../../common/SubscriptionInvoiceStatus"
/** 구독 인보이스 상태별 건수 */
export type SubscriptionInvoiceStatusCount = {
	/** 인보이스 상태 */
	status: SubscriptionInvoiceStatus
	/**
	 * 건수
	 * (int64)
	 */
	count: number
}
