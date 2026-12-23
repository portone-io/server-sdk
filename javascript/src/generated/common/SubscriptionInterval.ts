import type { SubscriptionIntervalUnit } from "./../common/SubscriptionIntervalUnit"
/** 구독 주기 */
export type SubscriptionInterval = {
	/** 주기 단위 */
	unit: SubscriptionIntervalUnit
	/**
	 * 주기 값
	 *
	 * 단위가 월이고 값이 1이면 한 달에 한 번 청구합니다.
	 * (int32)
	 */
	count: number
}
