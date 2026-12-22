/**
 * 빌링키 해지가 실패한 경우
 *
 * 고객 삭제에서만 발생합니다. 고객은 삭제되지 않았고, 구독은 이미 해지되었습니다.
 */
export type SubscriptionCustomerBulkFailureBillingKeyRevokeFailed = {
	type: "SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED"
	message?: string
	/** 결제사 오류 코드 */
	pgCode?: string
	/** 결제사 오류 메시지 */
	pgMessage?: string
}
