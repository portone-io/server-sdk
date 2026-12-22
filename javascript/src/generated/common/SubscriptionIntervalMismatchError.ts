/** 담긴 정기 상품들의 청구 주기가 서로 다르거나, 시작한 구독의 청구 주기와 다른 경우 */
export type SubscriptionIntervalMismatchError = {
	type: "SUBSCRIPTION_INTERVAL_MISMATCH"
	message?: string
}
