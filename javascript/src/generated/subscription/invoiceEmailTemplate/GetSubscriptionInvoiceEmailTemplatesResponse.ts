import type { PageInfo } from "./../../common/PageInfo"
import type { SubscriptionInvoiceEmailTemplate } from "./../../subscription/invoiceEmailTemplate/SubscriptionInvoiceEmailTemplate"
/** 인보이스 메일 템플릿 다건 조회 성공 응답 */
export type GetSubscriptionInvoiceEmailTemplatesResponse = {
	/** 조회된 인보이스 메일 템플릿 리스트 */
	items: SubscriptionInvoiceEmailTemplate[]
	/** 페이지 정보 */
	page: PageInfo
}
