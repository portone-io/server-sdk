import type { PageInput } from "./../../common/PageInput"
import type { SortOrder } from "./../../common/SortOrder"
import type { SubscriptionInvoiceFilterInput } from "./../../subscription/invoice/SubscriptionInvoiceFilterInput"
import type { SubscriptionInvoiceSortBy } from "./../../subscription/invoice/SubscriptionInvoiceSortBy"
import type { SubscriptionInvoiceStatus } from "./../../common/SubscriptionInvoiceStatus"
/** 구독 인보이스 다건 조회 입력 정보 */
export type GetSubscriptionInvoicesAllBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 페이지 정보 */
	page: PageInput
	/**
	 * 인보이스 상태 리스트
	 *
	 * 미입력 시 모든 상태를 조회합니다.
	 */
	statuses?: SubscriptionInvoiceStatus[]
	/** 조회 조건 */
	filter?: SubscriptionInvoiceFilterInput
	/**
	 * 정렬 기준
	 *
	 * 미입력 시 조회 기준 시점입니다.
	 */
	sortBy?: SubscriptionInvoiceSortBy
	/**
	 * 정렬 방향
	 *
	 * 미입력 시 내림차순입니다.
	 */
	sortOrder?: SortOrder
}
