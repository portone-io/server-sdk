import type { SubscriptionInvoiceItemForm } from "./../../subscription/invoice/SubscriptionInvoiceItemForm"
/** 구독 인보이스 수동 청구 입력 정보 */
export type CreateSubscriptionInvoiceBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 구독 아이디 */
	subscriptionId: string
	/**
	 * 청구 항목
	 *
	 * 등록된 상품이나 임의 항목을 담을 수 있습니다.
	 */
	items: SubscriptionInvoiceItemForm[]
	/** 메모 */
	memo?: string
}
