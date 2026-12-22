import type { PageInfo } from "./../../common/PageInfo"
import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
/** 구독 인보이스 다건 조회 성공 응답 */
export type GetSubscriptionInvoicesAllResponse = {
	/** 조회된 인보이스 리스트 */
	items: SubscriptionInvoice[]
	/** 페이지 정보 */
	page: PageInfo
}
