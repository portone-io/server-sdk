import type { PageInfo } from "./../../common/PageInfo"
import type { SubscriptionDiscount } from "./../../subscription/discount/SubscriptionDiscount"
/** 구독 할인 다건 조회 성공 응답 */
export type GetSubscriptionDiscountsResponse = {
	/** 조회된 구독 할인 리스트 */
	items: SubscriptionDiscount[]
	/** 페이지 정보 */
	page: PageInfo
}
