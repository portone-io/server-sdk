import type { PageInput } from "./../../common/PageInput"
/** 고객의 인보이스 다건 조회 입력 정보 */
export type GetSubscriptionCustomerInvoicesBody = {
	/**
	 * 상점 아이디
	 *
	 * 접근 권한이 있는 상점 아이디만 입력 가능하며, 미입력시 인증 정보의 상점 아이디를 사용합니다.
	 */
	storeId?: string
	/** 페이지 정보 */
	page: PageInput
	/**
	 * 조회 시작 일시
	 *
	 * 청구 일시 기준입니다. 미입력 시 90일 전입니다.
	 * (RFC 3339 date-time)
	 */
	from?: string
	/**
	 * 조회 종료 일시
	 *
	 * 청구 일시 기준입니다. 미입력 시 현재입니다.
	 * (RFC 3339 date-time)
	 */
	to?: string
}
