/** 구독 고객이 테스트 고객이 아닌 경우 */
export type SubscriptionCustomerNotInTestModeError = {
	type: "SUBSCRIPTION_CUSTOMER_NOT_IN_TEST_MODE"
	message?: string
}
