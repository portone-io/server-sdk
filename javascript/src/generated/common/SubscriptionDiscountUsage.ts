import type { SubscriptionDiscountAppliesTo } from "./../common/SubscriptionDiscountAppliesTo"
import type { SubscriptionDiscountDuration } from "./../common/SubscriptionDiscountDuration"
import type { SubscriptionDiscountUsageStatus } from "./../common/SubscriptionDiscountUsageStatus"
/**
 * 구독 할인 사용 현황
 *
 * 구독에 붙어 있는 할인의 적용 범위·지속 방식과 남은 회차, 상태입니다. 할인 금액 조건은 할인 아이디로 조회합니다.
 */
export type SubscriptionDiscountUsage = {
	/** 할인 아이디 */
	discountId: string
	/**
	 * 구독에 연결한 시각
	 * (RFC 3339 date-time)
	 */
	appliedAt: string
	/**
	 * 남은 적용 회차
	 *
	 * 소진 없이 계속 적용되는 할인은 없습니다.
	 * (int32)
	 */
	remainingCount?: number
	/** 사용 상태 */
	status: SubscriptionDiscountUsageStatus
	/** 적용 범위 */
	appliesTo: SubscriptionDiscountAppliesTo
	/** 지속 방식 */
	duration: SubscriptionDiscountDuration
}
