import type { PageInfo } from "./../../common/PageInfo"
import type { Subscription } from "./../../common/Subscription"
/** 고객의 구독 다건 조회 성공 응답 */
export type GetSubscriptionCustomerSubscriptionsResponse = {
	/** 조회된 구독 리스트 */
	items: Subscription[]
	/** 페이지 정보 */
	page: PageInfo
}
