/** 요청된 구독 인보이스가 존재하지 않는 경우 */
export type SubscriptionInvoiceNotFoundError = {
	type: "SUBSCRIPTION_INVOICE_NOT_FOUND"
	message?: string
}
