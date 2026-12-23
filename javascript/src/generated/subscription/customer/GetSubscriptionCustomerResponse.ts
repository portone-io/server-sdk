import type { SubscriptionCustomer } from "./../../common/SubscriptionCustomer"
/** 구독 고객 조회 성공 응답 */
export type GetSubscriptionCustomerResponse = {
	/** 조회된 고객 */
	customer: SubscriptionCustomer
}
