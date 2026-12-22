import type { PageInfo } from "./../../common/PageInfo"
import type { SubscriptionInvoice } from "./../../common/SubscriptionInvoice"
/** 고객의 인보이스 다건 조회 성공 응답 */
export type GetSubscriptionCustomerInvoicesResponse = {
	/** 조회된 인보이스 리스트 */
	items: SubscriptionInvoice[]
	/** 페이지 정보 */
	page: PageInfo
}
