import type { SubscriptionInvoiceMethod } from "./../../common/SubscriptionInvoiceMethod"
import type { SubscriptionInvoicePaymentTrigger } from "./../../subscription/invoice/SubscriptionInvoicePaymentTrigger"
/** 구독 인보이스 결제 시도 */
export type SubscriptionInvoicePaymentAttempt = {
	/**
	 * 시도 순번
	 *
	 * 인보이스 안에서 1부터 셉니다.
	 * (int32)
	 */
	sequence: number
	/** 시도 계기 */
	trigger: SubscriptionInvoicePaymentTrigger
	/** 결제 수단 */
	method?: SubscriptionInvoiceMethod
	/**
	 * 포트원 거래 아이디
	 *
	 * 조회에 실패했거나 거래가 만들어지기 전에 거절된 실패면 없습니다.
	 */
	txId?: string
	/** 결제사 거래 아이디 */
	pgTxId?: string
}
