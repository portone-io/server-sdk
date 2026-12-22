import type { Subscription } from "./../../common/Subscription"
import type { SubscriptionCustomer } from "./../../common/SubscriptionCustomer"
/** 구독 고객 등록 성공 응답 */
export type CreateSubscriptionCustomerResponse = {
	/** 등록된 고객 */
	customer: SubscriptionCustomer
	/**
	 * 함께 만들어진 구독
	 *
	 * 구독 정보를 함께 보낸 경우에만 존재합니다.
	 */
	subscription?: Subscription
}
