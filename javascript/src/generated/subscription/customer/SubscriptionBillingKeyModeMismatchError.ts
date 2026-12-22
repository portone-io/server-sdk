import type { SubscriptionCustomerMode } from "./../../subscription/customer/SubscriptionCustomerMode"
/** 구독 고객 모드와 다른 모드의 빌링키인 경우 */
export type SubscriptionBillingKeyModeMismatchError = {
	type: "SUBSCRIPTION_BILLING_KEY_MODE_MISMATCH"
	message?: string
	/** 구독 고객 모드 */
	customerMode: SubscriptionCustomerMode
	/** 빌링키 모드 */
	billingKeyMode: SubscriptionCustomerMode
}
