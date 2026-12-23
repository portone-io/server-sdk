/** 구독 고객에게 사용 가능한 빌링키가 없는 경우 */
export type SubscriptionCustomerHasNoBillingKeyError = {
	type: "SUBSCRIPTION_CUSTOMER_HAS_NO_BILLING_KEY"
	message?: string
}
