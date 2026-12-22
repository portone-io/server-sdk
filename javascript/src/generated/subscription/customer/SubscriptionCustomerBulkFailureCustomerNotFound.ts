/**
 * 구독 고객이 존재하지 않는 경우
 *
 * 삭제된 고객도 여기에 해당합니다.
 */
export type SubscriptionCustomerBulkFailureCustomerNotFound = {
	type: "SUBSCRIPTION_CUSTOMER_NOT_FOUND"
	message?: string
}
