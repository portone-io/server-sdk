/** 다른 구독 고객이 이미 사용 중인 빌링키인 경우 */
export type SubscriptionBillingKeyAlreadyRegisteredError = {
	type: "SUBSCRIPTION_BILLING_KEY_ALREADY_REGISTERED"
	message?: string
	/** 해당 빌링키를 사용 중인 고객 아이디 */
	customerId: string
}
