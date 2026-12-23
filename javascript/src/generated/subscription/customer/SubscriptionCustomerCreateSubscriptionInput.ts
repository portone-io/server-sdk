import type { Map_String } from "./../../common/Map_String"
import type { SubscriptionDiscountApplication } from "./../../common/SubscriptionDiscountApplication"
import type { SubscriptionInvoiceEmailLocale } from "./../../common/SubscriptionInvoiceEmailLocale"
import type { SubscriptionItem } from "./../../common/SubscriptionItem"
import type { SubscriptionPaymentOptions } from "./../../common/SubscriptionPaymentOptions"
/** 함께 만들 구독 정보 */
export type SubscriptionCustomerCreateSubscriptionInput = {
	/**
	 * 구독 아이디
	 *
	 * 미입력 시 자동 생성됩니다.
	 */
	id?: string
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
	 * 청구 시작일
	 *
	 * 미입력 시 오늘입니다.
	 * (yyyy-MM-dd)
	 */
	billStartDate?: string
	/**
	 * 구독 종료일
	 *
	 * 구독이 끝나는 날로, 청구 시작일보다 뒤여야 합니다. 이날과 그 뒤로는 청구하지 않습니다. 미입력 시 무기한입니다.
	 * (yyyy-MM-dd)
	 */
	endDate?: string
	/** 인보이스 메일 발송 여부 */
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
