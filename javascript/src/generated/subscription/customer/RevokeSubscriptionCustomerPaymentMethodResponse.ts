import type { SubscriptionCustomer } from "./../../common/SubscriptionCustomer"
/** 구독 고객 결제수단 해지 성공 응답 */
export type RevokeSubscriptionCustomerPaymentMethodResponse = {
	/** 반영된 고객 */
	customer: SubscriptionCustomer
}
