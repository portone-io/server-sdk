/** 같은 아이디의 구독이 이미 존재하는 경우 */
export type SubscriptionAlreadyExistsError = {
	type: "SUBSCRIPTION_ALREADY_EXISTS"
	message?: string
}
