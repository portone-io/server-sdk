import type { PageInfo } from "./../../common/PageInfo"
import type { SubscriptionCustomer } from "./../../common/SubscriptionCustomer"
import type { SubscriptionCustomerModeCount } from "./../../subscription/customer/SubscriptionCustomerModeCount"
/** 구독 고객 다건 조회 성공 응답 */
export type GetSubscriptionCustomersResponse = {
	/** 조회된 고객 리스트 */
	items: SubscriptionCustomer[]
	/**
	 * 페이지 정보
	 *
	 * 총 건수는 조회 조건을 모두 적용한 고객 수입니다.
	 */
	page: PageInfo
	/**
	 * 결제 구분별 고객 수
	 *
	 * 조회 조건에서 결제 구분 리스트만 빼고 센 고객 수입니다. 해당하는 고객이 없는 구분도 0으로 포함됩니다.
	 */
	modeCounts: SubscriptionCustomerModeCount[]
}
