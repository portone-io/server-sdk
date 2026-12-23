import type { Currency } from "./../common/Currency"
import type { SubscriptionInvoiceDiscountLine } from "./../common/SubscriptionInvoiceDiscountLine"
import type { SubscriptionInvoiceItem } from "./../common/SubscriptionInvoiceItem"
import type { SubscriptionInvoiceMethod } from "./../common/SubscriptionInvoiceMethod"
import type { SubscriptionInvoicePayment } from "./../common/SubscriptionInvoicePayment"
import type { SubscriptionInvoiceSettlement } from "./../common/SubscriptionInvoiceSettlement"
import type { SubscriptionInvoiceSource } from "./../common/SubscriptionInvoiceSource"
import type { SubscriptionInvoiceStatus } from "./../common/SubscriptionInvoiceStatus"
/** 구독 인보이스 */
export type SubscriptionInvoice = {
	/** 인보이스 아이디 */
	id: string
	/** 구독 아이디 */
	subscriptionId: string
	/** 고객 아이디 */
	customerId: string
	/**
	 * 청구 회차
	 *
	 * 수동 청구로 만든 인보이스에는 없습니다.
	 * (int32)
	 */
	sequence?: number
	/**
	 * 재생성 차수
	 *
	 * 같은 회차를 다시 생성할 때마다 1씩 늘어납니다.
	 * (int32)
	 */
	regenerationSeq: number
	/** 인보이스 상태 */
	status: SubscriptionInvoiceStatus
	/** 생성 경로 */
	source: SubscriptionInvoiceSource
	/**
	 * 청구 일시
	 * (RFC 3339 date-time)
	 */
	billingAt: string
	/** 청구 항목 */
	items: SubscriptionInvoiceItem[]
	/** 적용된 할인 내역 */
	discounts: SubscriptionInvoiceDiscountLine[]
	/** 통화 */
	currency: Currency
	/**
	 * 공급가액
	 * (int64)
	 */
	supplyAmount: number
	/**
	 * 부가세
	 *
	 * KRW에서만 계산하며 다른 통화는 0입니다. 면세 금액에는 붙지 않습니다.
	 * (int64)
	 */
	vatAmount: number
	/**
	 * 면세 금액
	 *
	 * 청구 총액 중 면세 금액입니다. 면세 상품이 없으면 0입니다.
	 * (int64)
	 */
	taxFreeAmount: number
	/**
	 * 청구 총액
	 * (int64)
	 */
	totalAmount: number
	/** 결제 수단 */
	method: SubscriptionInvoiceMethod
	/**
	 * 결제 정보
	 *
	 * 결제를 시도하기 전이거나 0원 청구, 수동 완납이면 없습니다.
	 */
	payment?: SubscriptionInvoicePayment
	/**
	 * 테스트 여부
	 *
	 * 인보이스를 발행한 시점 고객의 테스트 여부입니다.
	 */
	isTest: boolean
	/**
	 * 수동 완납 정보
	 *
	 * 수동 완납한 인보이스에만 존재합니다.
	 */
	settlement?: SubscriptionInvoiceSettlement
	/**
	 * 고객 이름
	 *
	 * 목록·단건 조회에서만 존재합니다.
	 */
	customerName?: string
	/** 메모 */
	memo?: string
	/**
	 * 결제 완료 시각
	 * (RFC 3339 date-time)
	 */
	paidAt?: string
	/**
	 * 취소 시각
	 * (RFC 3339 date-time)
	 */
	canceledAt?: string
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
