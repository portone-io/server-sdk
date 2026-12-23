import type { SubscriptionDiscountAppliesTo } from "./../common/SubscriptionDiscountAppliesTo"
/** 구독 할인 제거 입력 정보 */
export type RemoveSubscriptionDiscountBody = {
	/**
	 * 제거할 적용 범위
	 *
	 * 미입력 시 그 할인이 붙은 모든 범위를 제거합니다.
	 */
	appliesTo?: SubscriptionDiscountAppliesTo
}
