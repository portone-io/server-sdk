import type { EasyPayProvider } from "./../common/EasyPayProvider"
import type { SubscriptionCustomerCard } from "./../common/SubscriptionCustomerCard"
import type { SubscriptionCustomerEasyPayMethod } from "./../common/SubscriptionCustomerEasyPayMethod"
import type { SubscriptionCustomerEasyPayMethodType } from "./../common/SubscriptionCustomerEasyPayMethodType"
/** 구독 고객 간편결제 정보 */
export type SubscriptionCustomerEasyPay = {
	/**
	 * 간편결제사
	 *
	 * 알 수 없는 간편결제사면 없습니다.
	 */
	provider?: EasyPayProvider
	/**
	 * 간편결제 수단
	 *
	 * 결제사가 간편결제 수단을 주지 않았으면 없습니다.
	 */
	method?: SubscriptionCustomerEasyPayMethod
	/**
	 * 하위 결제수단
	 *
	 * 결제사가 하위 수단을 주지 않았으면 없습니다.
	 */
	methodType?: SubscriptionCustomerEasyPayMethodType
	/**
	 * 카드
	 *
	 * 하위 수단이 카드이고 결제사가 카드 정보를 준 경우에만 있습니다.
	 */
	card?: SubscriptionCustomerCard
	/**
	 * 은행 이름
	 *
	 * 하위 수단이 계좌이고 은행 이름을 아는 경우에만 있습니다.
	 */
	bankName?: string
}
