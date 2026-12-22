import type { Map_String } from "./../../common/Map_String"
import type { PageInput } from "./../../common/PageInput"
import type { SubscriptionCustomerFilterInput } from "./../../subscription/customer/SubscriptionCustomerFilterInput"
/** 구독 고객 다건 조회 입력 정보 */
export type GetSubscriptionCustomersBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 페이지 정보 */
	page: PageInput
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 key-value가 모두 일치하는 고객만 조회합니다.
	 */
	metadata?: Map_String
	/** 조회 조건 */
	filter?: SubscriptionCustomerFilterInput
}
