import type { Country } from "./../common/Country"
import type { Locale } from "./../common/Locale"
import type { PaymentProductType } from "./../common/PaymentProductType"
/**
 * 구독 결제 옵션
 *
 * 매 회차 결제 요청에 그대로 실리는 값입니다. 빌링키 결제 예약의 같은 이름 필드와 의미가 같습니다.
 */
export type SubscriptionPaymentOptions = {
	/**
	 * 결제 시 사용할 언어
	 *
	 * 엑심베이의 경우 필수 입력입니다.
	 */
	locale?: Locale
	/** 상품 유형 */
	productType?: PaymentProductType
	/**
	 * 할부 개월 수
	 * (int32)
	 */
	installmentMonth?: number
	/** 무이자 할부 이자를 고객사가 부담할지 여부 */
	useFreeInterestFromMerchant?: boolean
	/** 카드 포인트 사용 여부 */
	useCardPoint?: boolean
	/** 결제 국가 */
	country?: Country
	/** PG사별 추가 파라미터 ("PG사별 연동 가이드" 참고) */
	bypass?: object
	/** 사용자 지정 데이터 */
	customData?: string
}
