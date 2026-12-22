import type { SubscriptionProduct } from "./../../subscription/product/SubscriptionProduct"
/** 구독 상품 보관 성공 응답 */
export type ArchiveSubscriptionProductResponse = {
	/** 반영된 구독 상품 */
	product: SubscriptionProduct
}
