import type { Map_String } from "./../common/Map_String"
import type { PageInput } from "./../common/PageInput"
import type { SortOrder } from "./../common/SortOrder"
import type { SubscriptionIntervalUnit } from "./../common/SubscriptionIntervalUnit"
import type { SubscriptionLatestInvoiceStatusFilter } from "./../subscription/SubscriptionLatestInvoiceStatusFilter"
import type { SubscriptionSortBy } from "./../subscription/SubscriptionSortBy"
import type { SubscriptionStatus } from "./../common/SubscriptionStatus"
/** 구독 다건 조회 입력 정보 */
export type GetSubscriptionsBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 페이지 정보 */
	page: PageInput
	/**
	 * 구독 상태
	 *
	 * 구독 상태 리스트와 함께 입력할 수 없습니다.
	 */
	status?: SubscriptionStatus
	/** 고객 아이디 */
	customerId?: string
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 key-value가 모두 일치하는 구독만 조회합니다.
	 */
	metadata?: Map_String
	/**
	 * 구독 상태 리스트
	 *
	 * 미입력 시 모든 상태를 조회합니다. 구독 상태와 함께 입력할 수 없습니다.
	 */
	statuses?: SubscriptionStatus[]
	/**
	 * 청구 주기 단위 리스트
	 *
	 * 미입력 시 모든 청구 주기를 조회합니다. 청구 주기가 없는 구독은 이 조건을 입력하면 조회되지 않습니다.
	 */
	intervalUnits?: SubscriptionIntervalUnit[]
	/**
	 * 마지막 인보이스 상태 리스트
	 *
	 * 미입력 시 마지막 인보이스 상태와 관계없이 조회합니다.
	 */
	latestInvoiceStatuses?: SubscriptionLatestInvoiceStatusFilter[]
	/**
	 * 정렬 기준
	 *
	 * 미입력 시 생성 일시입니다. 값이 없는 구독은 정렬 방향과 관계없이 맨 뒤에 오고, 값이 같은 구독은 생성 일시 내림차순으로 정렬합니다.
	 */
	sortBy?: SubscriptionSortBy
	/**
	 * 정렬 방향
	 *
	 * 미입력 시 내림차순입니다.
	 */
	sortOrder?: SortOrder
}
