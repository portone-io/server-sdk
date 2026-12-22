import type { SubscriptionCustomer } from "./../../common/SubscriptionCustomer"
import type { SubscriptionCustomerBulkFailure } from "./../../subscription/customer/SubscriptionCustomerBulkFailure"
/** 구독 고객 한 건의 처리 결과 */
export type SubscriptionCustomerBulkItem = {
	/** 고객 아이디 */
	customerId: string
	/**
	 * 반영된 고객
	 *
	 * 처리한 경우에만 있습니다.
	 */
	customer?: SubscriptionCustomer
	/**
	 * 처리하지 못한 사유
	 *
	 * 처리하지 못한 경우에만 있습니다.
	 */
	failure?: SubscriptionCustomerBulkFailure
}
