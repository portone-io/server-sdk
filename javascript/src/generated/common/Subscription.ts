import type { Currency } from "./../common/Currency"
import type { Map_String } from "./../common/Map_String"
import type { SubscriptionDiscountUsage } from "./../common/SubscriptionDiscountUsage"
import type { SubscriptionEndReason } from "./../common/SubscriptionEndReason"
import type { SubscriptionInterval } from "./../common/SubscriptionInterval"
import type { SubscriptionInvoiceEmailLocale } from "./../common/SubscriptionInvoiceEmailLocale"
import type { SubscriptionItem } from "./../common/SubscriptionItem"
import type { SubscriptionPaymentOptions } from "./../common/SubscriptionPaymentOptions"
import type { SubscriptionStatus } from "./../common/SubscriptionStatus"
/** 구독 */
export type Subscription = {
	/**
	 * 구독 아이디
	 *
	 * 고객사가 직접 부여하거나 미입력 시 자동 생성됩니다.
	 */
	id: string
	/**
	 * 고객 아이디
	 *
	 * 청구에는 이 고객의 현재 빌링키를 사용합니다.
	 */
	customerId: string
	/** 구독 항목 */
	items: SubscriptionItem[]
	/**
	 * 청구 주기
	 *
	 * 담긴 정기 상품들의 공통 주기입니다. 일회성 상품만 담긴 구독에는 없습니다.
	 */
	interval?: SubscriptionInterval
	/**
	 * 통화
	 *
	 * 청구 통화입니다. 담긴 상품들의 통화와 같고, 시작한 구독은 통화가 바뀌지 않습니다.
	 */
	currency: Currency
	/**
	 * 청구 시작일
	 *
	 * 구독 시작일이자 청구 기준일의 최초 출처입니다. 사전 등록한 구독은 구독 등록이 끝난 날로 정해지며, 그 전에는 없습니다.
	 * (yyyy-MM-dd)
	 */
	billStartDate?: string
	/**
	 * 구독 종료일
	 *
	 * 구독이 끝나는 날입니다. 이날과 그 뒤로는 청구하지 않고, 이날이 되면 구독을 종료합니다. 없으면 무기한입니다.
	 * (yyyy-MM-dd)
	 */
	endDate?: string
	/**
	 * 청구 기준일
	 *
	 * 이후 회차를 계산하는 기준입니다. 정기결제일을 옮기면 이 값이 바뀝니다. 사전 등록한 구독은 구독 등록 전에는 없습니다.
	 * (yyyy-MM-dd)
	 */
	anchorDate?: string
	/**
	 * 청구 기준 시각
	 *
	 * 구독을 만든 시각(사전 등록한 구독은 구독 등록이 끝난 시각)으로 정해지며 고객사가 입력하지 않습니다. 구독 등록 전에는 없습니다.
	 */
	anchorTime?: string
	/**
	 * 마지막 청구 시각
	 * (RFC 3339 date-time)
	 */
	lastBilledAt?: string
	/**
	 * 다음 청구 예정 시각
	 *
	 * 일시중지·종료 상태이거나 사전 등록 후 구독 등록 전이면 없습니다.
	 * (RFC 3339 date-time)
	 */
	nextBillingAt?: string
	/** 붙어 있는 할인 */
	discounts: SubscriptionDiscountUsage[]
	/** 인보이스 메일 발송 여부 */
	sendInvoiceEmail: boolean
	/** 구독 상태 */
	status: SubscriptionStatus
	/**
	 * 종료 시각
	 * (RFC 3339 date-time)
	 */
	endedAt?: string
	/** 종료 사유 */
	endReason?: SubscriptionEndReason
	/** 사용자 정의 데이터 */
	metadata: Map_String
	/** 결제 옵션 */
	paymentOptions: SubscriptionPaymentOptions
	/**
	 * 테스트 여부
	 *
	 * 고객이 테스트 채널 빌링키를 쓰면 true입니다. 고객이 빌링키를 등록한 적이 없으면 없습니다.
	 */
	isTest?: boolean
	/**
	 * 메모
	 *
	 * 고객사 내부 메모입니다.
	 */
	memo?: string
	/**
	 * 인보이스 메일 언어
	 *
	 * 지정하지 않았으면 없습니다. 이때 메일은 한국어로 보냅니다.
	 */
	invoiceEmailLocale?: SubscriptionInvoiceEmailLocale
	/**
	 * 생성 시각
	 * (RFC 3339 date-time)
	 */
	createdAt: string
	/**
	 * 수정 시각
	 * (RFC 3339 date-time)
	 */
	updatedAt: string
}
