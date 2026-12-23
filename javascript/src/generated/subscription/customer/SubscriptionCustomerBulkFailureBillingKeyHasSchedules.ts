/**
 * 해지하려는 빌링키에 예약 결제가 걸려 있는 경우
 *
 * 고객 삭제에서만 발생합니다. 고객은 삭제되지 않았고, 구독은 이미 해지되었습니다.
 */
export type SubscriptionCustomerBulkFailureBillingKeyHasSchedules = {
	type: "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES"
	message?: string
}
