import type { PageInput } from "./../../common/PageInput"
import type { SubscriptionStatus } from "./../../common/SubscriptionStatus"
/** 고객의 구독 다건 조회 입력 정보 */
export type GetSubscriptionCustomerSubscriptionsBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 페이지 정보 */
	page: PageInput
	/** 구독 상태 */
	status?: SubscriptionStatus
}
