/** 구독 할인의 적용 마감일이 지난 경우 */
export type SubscriptionDiscountRedeemByPassedError = {
	type: "SUBSCRIPTION_DISCOUNT_REDEEM_BY_PASSED"
	message?: string
}
