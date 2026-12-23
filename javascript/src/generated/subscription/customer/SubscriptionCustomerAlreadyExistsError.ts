/**
 * 같은 아이디의 구독 고객이 이미 존재하는 경우
 *
 * 삭제된 고객의 아이디도 다시 쓸 수 없습니다.
 */
export type SubscriptionCustomerAlreadyExistsError = {
	type: "SUBSCRIPTION_CUSTOMER_ALREADY_EXISTS"
	message?: string
}
