import type { SubscriptionCustomerModeFilter } from "./../../subscription/customer/SubscriptionCustomerModeFilter"
import type { SubscriptionCustomerPaymentMethodFilter } from "./../../subscription/customer/SubscriptionCustomerPaymentMethodFilter"
import type { SubscriptionCustomerStatus } from "./../../common/SubscriptionCustomerStatus"
/**
 * 구독 고객 조회 조건
 *
 * 입력한 조건을 모두 만족하는 고객만 조회합니다. 삭제된 고객은 조회되지 않습니다.
 */
export type SubscriptionCustomerFilterInput = {
	/**
	 * 등록 시작 일시
	 *
	 * 고객 생성 시각 기준이며, 미입력 시 제한하지 않습니다.
	 * (RFC 3339 date-time)
	 */
	createdFrom?: string
	/**
	 * 등록 종료 일시
	 *
	 * 고객 생성 시각 기준이며, 미입력 시 제한하지 않습니다.
	 * (RFC 3339 date-time)
	 */
	createdTo?: string
	/**
	 * 고객 아이디
	 *
	 * 부분 일치이며 대소문자를 구분하지 않습니다.
	 */
	id?: string
	/**
	 * 고객명
	 *
	 * 부분 일치이며 대소문자를 구분하지 않습니다.
	 */
	name?: string
	/**
	 * 이메일
	 *
	 * 부분 일치이며 대소문자를 구분하지 않습니다. 개인정보가 가려져 조회되는 권한으로는 사용할 수 없습니다.
	 */
	email?: string
	/**
	 * 휴대폰 번호
	 *
	 * 부분 일치이며, 하이픈 등을 뺀 숫자만 비교해도 일치하면 조회합니다. 개인정보가 가려져 조회되는 권한으로는 사용할 수 없습니다.
	 */
	phoneNumber?: string
	/**
	 * 결제 구분 리스트
	 *
	 * 미입력 시 모든 구분을 조회합니다. 결제 구분별 고객 수에는 이 조건이 적용되지 않습니다.
	 */
	modes?: SubscriptionCustomerModeFilter[]
	/**
	 * 결제수단 리스트
	 *
	 * 미입력 시 모든 결제수단을 조회합니다.
	 */
	paymentMethods?: SubscriptionCustomerPaymentMethodFilter[]
	/**
	 * 고객 상태 리스트
	 *
	 * 미입력 시 모든 상태를 조회합니다.
	 */
	statuses?: SubscriptionCustomerStatus[]
}
