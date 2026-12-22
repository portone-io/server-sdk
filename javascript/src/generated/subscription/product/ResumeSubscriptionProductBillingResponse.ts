import type { SubscriptionProduct } from "./../../subscription/product/SubscriptionProduct"
/** 구독 상품 청구 재개 성공 응답 */
export type ResumeSubscriptionProductBillingResponse = {
	/** 반영된 구독 상품 */
	product: SubscriptionProduct
}
