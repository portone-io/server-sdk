/** 해지하려는 빌링키에 예약 결제가 걸려 있는 경우 */
export type SubscriptionBillingKeyHasSchedulesError = {
	type: "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES"
	message?: string
}
