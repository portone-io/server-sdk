import type { SubscriptionInvoiceSettlementMethod } from "./../../common/SubscriptionInvoiceSettlementMethod"
/** 구독 인보이스 수동 완납 입력 정보 */
export type SettleSubscriptionInvoiceBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 완납 방법 */
	method: SubscriptionInvoiceSettlementMethod
	/**
	 * 입금 시각
	 *
	 * 실제로 돈을 받은 시각입니다. 지금보다 뒤일 수 없습니다.
	 * (RFC 3339 date-time)
	 */
	paidAt: string
	/**
	 * 입금자명
	 *
	 * 1자 이상 256자 이하입니다.
	 */
	depositorName?: string
	/**
	 * 메모
	 *
	 * 완납 처리한 경위를 남겨둘 수 있습니다.
	 */
	memo?: string
}
