import type { Map_String } from "./../common/Map_String"
import type { SubscriptionIntervalUnit } from "./../common/SubscriptionIntervalUnit"
import type { SubscriptionLatestInvoiceStatusFilter } from "./../subscription/SubscriptionLatestInvoiceStatusFilter"
/** 구독 집계 조회 입력 정보 */
export type GetSubscriptionStatsBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 고객 아이디 */
	customerId?: string
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 key-value가 모두 일치하는 구독만 셉니다.
	 */
	metadata?: Map_String
	/**
	 * 청구 주기 단위 리스트
	 *
	 * 미입력 시 모든 청구 주기를 셉니다. 청구 주기가 없는 구독은 이 조건을 입력하면 세지 않습니다.
	 */
	intervalUnits?: SubscriptionIntervalUnit[]
	/**
	 * 마지막 인보이스 상태 리스트
	 *
	 * 미입력 시 마지막 인보이스 상태와 관계없이 셉니다.
	 */
	latestInvoiceStatuses?: SubscriptionLatestInvoiceStatusFilter[]
}
