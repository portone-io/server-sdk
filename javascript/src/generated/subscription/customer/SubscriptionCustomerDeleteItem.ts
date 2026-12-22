import type { SubscriptionCustomerBulkFailure } from "./../../subscription/customer/SubscriptionCustomerBulkFailure"
/** 구독 고객 한 건의 삭제 결과 */
export type SubscriptionCustomerDeleteItem = {
	/** 고객 아이디 */
	customerId: string
	/**
	 * 삭제 시각
	 *
	 * 삭제한 경우에만 있습니다. 이미 삭제된 고객이면 처음 삭제한 시각입니다.
	 * (RFC 3339 date-time)
	 */
	deletedAt?: string
	/**
	 * 삭제하지 못한 사유
	 *
	 * 삭제하지 못한 경우에만 있습니다.
	 */
	failure?: SubscriptionCustomerBulkFailure
}
