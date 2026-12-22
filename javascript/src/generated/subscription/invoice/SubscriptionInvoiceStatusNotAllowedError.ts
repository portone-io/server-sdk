import type { SubscriptionInvoiceStatus } from "./../../common/SubscriptionInvoiceStatus"
/** 현재 인보이스 상태에서 허용되지 않는 요청인 경우 */
export type SubscriptionInvoiceStatusNotAllowedError = {
	type: "SUBSCRIPTION_INVOICE_STATUS_NOT_ALLOWED"
	message?: string
	/** 현재 인보이스 상태 */
	status: SubscriptionInvoiceStatus
}
