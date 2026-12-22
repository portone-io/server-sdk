import type { CashReceiptInputType } from "./../common/CashReceiptInputType"
import type { IssueCashReceiptCustomerInputIdentityNumberType } from "./../common/IssueCashReceiptCustomerInputIdentityNumberType"
/** 현금영수증 입력 정보 */
export type CashReceiptInput = {
	/** 현금영수증 유형 */
	type: CashReceiptInputType
	/**
	 * 사용자 식별 번호
	 *
	 * 미발행 유형 선택 시 입력하지 않습니다.
	 */
	customerIdentityNumber?: string
	/**
	 * 사용자 식별 번호 유형
	 *
	 * 사용자 식별 번호가 어떤 종류의 번호인지 명시합니다.
	 */
	customerIdentityNumberType?: IssueCashReceiptCustomerInputIdentityNumberType
}
