import type { SubscriptionCustomerBulkItem } from "./../../subscription/customer/SubscriptionCustomerBulkItem"
/** 구독 고객 일괄 재개 성공 응답 */
export type ResumeSubscriptionCustomersResponse = {
	/**
	 * 건별 결과
	 *
	 * 요청한 순서대로입니다.
	 */
	items: SubscriptionCustomerBulkItem[]
}
