import type { Map_String } from "./../common/Map_String"
import type { SubscriptionDiscountApplication } from "./../common/SubscriptionDiscountApplication"
import type { SubscriptionInvoiceEmailLocale } from "./../common/SubscriptionInvoiceEmailLocale"
import type { SubscriptionItem } from "./../common/SubscriptionItem"
import type { SubscriptionPaymentOptions } from "./../common/SubscriptionPaymentOptions"
import type { SubscriptionPreRegisterCustomerInput } from "./../subscription/SubscriptionPreRegisterCustomerInput"
/** 구독 사전 등록 입력 정보 */
export type PreRegisterSubscriptionBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/**
	 * 구독 아이디
	 *
	 * 미입력 시 자동 생성됩니다.
	 */
	id?: string
	/** 구독 고객 */
	customer: SubscriptionPreRegisterCustomerInput
	/**
	 * 구독 항목
	 *
	 * 정기 과금 상품이 하나 이상 있어야 합니다.
	 */
	items: SubscriptionItem[]
	/**
	 * 붙일 할인
	 *
	 * 할인마다 적용 범위와 지속 방식을 정합니다.
	 */
	discounts?: SubscriptionDiscountApplication[]
	/**
	 * 구독 종료일
	 *
	 * 구독이 끝나는 날로, 오늘보다 뒤여야 합니다. 이날이 되면 구독 등록을 할 수 없습니다. 미입력 시 무기한입니다.
	 * (yyyy-MM-dd)
	 */
	endDate?: string
	/**
	 * 인보이스 메일 발송 여부
	 *
	 * 미입력 시 고객 이메일이 있으면 발송합니다.
	 */
	sendInvoiceEmail?: boolean
	/** 사용자 정의 데이터 */
	metadata?: Map_String
	/**
	 * 결제 옵션
	 *
	 * 매 회차 결제 요청에 그대로 실립니다. 미입력 시 모두 비어 있습니다.
	 */
	paymentOptions?: SubscriptionPaymentOptions
	/**
	 * 메모
	 *
	 * 고객사 내부 메모입니다.
	 */
	memo?: string
	/**
	 * 인보이스 메일 언어
	 *
	 * 결제 결과 메일을 보낼 언어입니다. 미입력 시 한국어로 보냅니다. 결제 옵션의 언어와는 무관합니다.
	 */
	invoiceEmailLocale?: SubscriptionInvoiceEmailLocale
}
