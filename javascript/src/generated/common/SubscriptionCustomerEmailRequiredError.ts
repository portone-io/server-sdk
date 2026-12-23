/** 인보이스 메일을 보내려는데 구독 고객의 이메일이 없는 경우 */
export type SubscriptionCustomerEmailRequiredError = {
	type: "SUBSCRIPTION_CUSTOMER_EMAIL_REQUIRED"
	message?: string
}
