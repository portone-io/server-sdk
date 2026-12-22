/** 요청된 구독이 존재하지 않는 경우 */
export type SubscriptionNotFoundError = {
	type: "SUBSCRIPTION_NOT_FOUND"
	message?: string
}
