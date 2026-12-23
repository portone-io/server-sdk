import type { SubscriptionStatusCount } from "./../subscription/SubscriptionStatusCount"
/** 구독 집계 조회 성공 응답 */
export type GetSubscriptionStatsResponse = {
	/**
	 * 상태별 건수
	 *
	 * 모든 구독 상태가 하나씩 담깁니다. 해당하는 구독이 없는 상태의 건수는 0입니다.
	 */
	statusCounts: SubscriptionStatusCount[]
}
