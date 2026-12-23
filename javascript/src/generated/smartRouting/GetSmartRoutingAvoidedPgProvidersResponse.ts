import type { SmartRoutingAvoidedPgProvider } from "./../smartRouting/SmartRoutingAvoidedPgProvider"
/** 스마트 라우팅 제외 PG사 다건 조회 성공 응답 */
export type GetSmartRoutingAvoidedPgProvidersResponse = {
	/** 제외 중인 PG사 리스트 */
	items: SmartRoutingAvoidedPgProvider[]
}
