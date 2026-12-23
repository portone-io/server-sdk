import type { SubscriptionCustomerModeFilter } from "./../../subscription/customer/SubscriptionCustomerModeFilter"
/** 결제 구분별 구독 고객 수 */
export type SubscriptionCustomerModeCount = {
	/** 결제 구분 */
	mode: SubscriptionCustomerModeFilter
	/**
	 * 고객 수
	 * (int32)
	 */
	count: number
}
