import type { SubscriptionCustomerCard } from "./../common/SubscriptionCustomerCard"
/** 카드 */
export type SubscriptionCustomerEasyPayCard = {
	/** 구독 고객 간편결제 수단 */
	type: "CARD"
	/** 카드 정보 */
	card: SubscriptionCustomerCard
}
