/** 요청된 구독 고객이 존재하지 않는 경우 */
export type SubscriptionCustomerNotFoundError = {
	type: "SUBSCRIPTION_CUSTOMER_NOT_FOUND"
	message?: string
}
