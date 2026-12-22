import type { Unrecognized } from "./../../../utils/unrecognized"
import type { SubscriptionCustomerBulkFailureBillingKeyHasSchedules } from "./../../subscription/customer/SubscriptionCustomerBulkFailureBillingKeyHasSchedules"
import type { SubscriptionCustomerBulkFailureBillingKeyRevokeFailed } from "./../../subscription/customer/SubscriptionCustomerBulkFailureBillingKeyRevokeFailed"
import type { SubscriptionCustomerBulkFailureCustomerHasInvoices } from "./../../subscription/customer/SubscriptionCustomerBulkFailureCustomerHasInvoices"
import type { SubscriptionCustomerBulkFailureCustomerNotFound } from "./../../subscription/customer/SubscriptionCustomerBulkFailureCustomerNotFound"
import type { SubscriptionCustomerBulkFailureInternal } from "./../../subscription/customer/SubscriptionCustomerBulkFailureInternal"
/** 구독 고객 일괄 처리에서 한 건을 처리하지 못한 사유 */
export type SubscriptionCustomerBulkFailure =
	/** 그 건을 처리하다 오류가 발생한 경우 */
	| SubscriptionCustomerBulkFailureInternal
	/** 해지하려는 빌링키에 예약 결제가 걸려 있는 경우 */
	| SubscriptionCustomerBulkFailureBillingKeyHasSchedules
	/** 빌링키 해지가 실패한 경우 */
	| SubscriptionCustomerBulkFailureBillingKeyRevokeFailed
	/** 인보이스가 있는 고객을 삭제하려는 경우 */
	| SubscriptionCustomerBulkFailureCustomerHasInvoices
	/** 구독 고객이 존재하지 않는 경우 */
	| SubscriptionCustomerBulkFailureCustomerNotFound
	| { readonly type: Unrecognized }

export function isUnrecognizedSubscriptionCustomerBulkFailure(entity: SubscriptionCustomerBulkFailure): entity is { readonly type: Unrecognized } {
	return entity.type !== "INTERNAL"
		&& entity.type !== "SUBSCRIPTION_BILLING_KEY_HAS_SCHEDULES"
		&& entity.type !== "SUBSCRIPTION_BILLING_KEY_REVOKE_FAILED"
		&& entity.type !== "SUBSCRIPTION_CUSTOMER_HAS_INVOICES"
		&& entity.type !== "SUBSCRIPTION_CUSTOMER_NOT_FOUND"
}
