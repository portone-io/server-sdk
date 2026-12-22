import type { SubscriptionCustomerDeleteItem } from "./../../subscription/customer/SubscriptionCustomerDeleteItem"
/** 구독 고객 일괄 삭제 성공 응답 */
export type DeleteSubscriptionCustomersResponse = {
	/**
	 * 건별 결과
	 *
	 * 요청한 순서대로입니다.
	 */
	items: SubscriptionCustomerDeleteItem[]
}
