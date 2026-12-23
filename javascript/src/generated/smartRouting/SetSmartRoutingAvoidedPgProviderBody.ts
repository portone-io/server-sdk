/** 스마트 라우팅 제외 PG사 등록 입력 정보 */
export type SetSmartRoutingAvoidedPgProviderBody = {
	/**
	 * 제외 만료 시점
	 *
	 * 현재보다 이후 시점이어야 합니다. 값을 입력하지 않으면 해제할 때까지 제외합니다.
	 * (RFC 3339 date-time)
	 */
	until?: string
}
