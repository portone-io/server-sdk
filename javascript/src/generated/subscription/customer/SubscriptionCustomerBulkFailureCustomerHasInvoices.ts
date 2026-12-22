/**
 * 인보이스가 있는 고객을 삭제하려는 경우
 *
 * 고객 삭제에서만 발생합니다. 고객·구독·빌링키는 그대로입니다.
 */
export type SubscriptionCustomerBulkFailureCustomerHasInvoices = {
	type: "SUBSCRIPTION_CUSTOMER_HAS_INVOICES"
	message?: string
}
