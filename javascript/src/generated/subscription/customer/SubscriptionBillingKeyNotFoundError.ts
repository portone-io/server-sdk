/** 구독에 사용할 수 있는 빌링키가 아닌 경우 */
export type SubscriptionBillingKeyNotFoundError = {
	type: "SUBSCRIPTION_BILLING_KEY_NOT_FOUND"
	message?: string
}
