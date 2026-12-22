/** 빌링키 해지가 실패한 경우 */
export type SubscriptionBillingKeyRevokeFailedError = {
	type: "SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED"
	message?: string
	/** 결제사 오류 코드 */
	pgCode?: string
	/** 결제사 오류 메시지 */
	pgMessage?: string
}
