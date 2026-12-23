import type { SubscriptionCustomer } from "./../../common/SubscriptionCustomer"
/** 구독 고객 정보 수정 성공 응답 */
export type UpdateSubscriptionCustomerResponse = {
	/** 수정된 고객 */
	customer: SubscriptionCustomer
}
