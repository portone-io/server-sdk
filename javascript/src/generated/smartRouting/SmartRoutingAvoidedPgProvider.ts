import type { PgProvider } from "./../common/PgProvider"
/**
 * 스마트 라우팅 제외 PG사
 *
 * 스마트 라우팅 그룹으로 요청한 결제에서 제외하는 PG사
 */
export type SmartRoutingAvoidedPgProvider = {
	/** PG사 */
	pgProvider: PgProvider
	/**
	 * 제외 만료 시점
	 *
	 * 값이 없으면 해제할 때까지 제외합니다.
	 * (RFC 3339 date-time)
	 */
	until?: string
}
