import { SmartRoutingError } from "./SmartRoutingError"
import type { Unrecognized } from "./../../utils/unrecognized"
import { encodePathParameter, USER_AGENT, type PortOneClientInit } from "../../client"
import type { DeleteSmartRoutingAvoidedPgProviderResponse } from "../../generated/smartRouting/DeleteSmartRoutingAvoidedPgProviderResponse"
import type { ForbiddenError } from "../../generated/common/ForbiddenError"
import type { GetSmartRoutingAvoidedPgProvidersResponse } from "../../generated/smartRouting/GetSmartRoutingAvoidedPgProvidersResponse"
import type { InvalidRequestError } from "../../generated/common/InvalidRequestError"
import type { PgProvider } from "../../generated/common/PgProvider"
import type { SetSmartRoutingAvoidedPgProviderResponse } from "../../generated/smartRouting/SetSmartRoutingAvoidedPgProviderResponse"
import type { UnauthorizedError } from "../../generated/common/UnauthorizedError"
/**
 * 포트원 API 클라이언트를 생성합니다.
 */
export function SmartRoutingClient(init: PortOneClientInit): SmartRoutingClient {
	const baseUrl = init.baseUrl ?? "https://api.portone.io"
	const secret = init.secret
	return {
		getSmartRoutingAvoidedPgProviders: async (
			options?: {
			}
		): Promise<GetSmartRoutingAvoidedPgProvidersResponse> => {
			const response = await fetch(
				new URL("/smart-routing/avoided-pg-providers", baseUrl),
				{
					method: "GET",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new GetSmartRoutingAvoidedPgProvidersError(await response.json())
			}
			return response.json()
		},
		setSmartRoutingAvoidedPgProvider: async (
			options: {
				pgProvider: PgProvider,
				until?: string,
			}
		): Promise<SetSmartRoutingAvoidedPgProviderResponse> => {
			const {
				pgProvider,
				until,
			} = options
			const requestBody = JSON.stringify({
				until,
			})
			const response = await fetch(
				new URL(`/smart-routing/avoided-pg-providers/${encodePathParameter(pgProvider)}`, baseUrl),
				{
					method: "PUT",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
					body: requestBody,
				},
			)
			if (!response.ok) {
				throw new SetSmartRoutingAvoidedPgProviderError(await response.json())
			}
			return response.json()
		},
		deleteSmartRoutingAvoidedPgProvider: async (
			options: {
				pgProvider: PgProvider,
			}
		): Promise<DeleteSmartRoutingAvoidedPgProviderResponse> => {
			const {
				pgProvider,
			} = options
			const response = await fetch(
				new URL(`/smart-routing/avoided-pg-providers/${encodePathParameter(pgProvider)}`, baseUrl),
				{
					method: "DELETE",
					headers: {
						Authorization: `PortOne ${secret}`,
						"User-Agent": USER_AGENT,
					},
				},
			)
			if (!response.ok) {
				throw new DeleteSmartRoutingAvoidedPgProviderError(await response.json())
			}
			return response.json()
		},
	}
}
export type SmartRoutingClient = {
	/**
	 * 스마트 라우팅 제외 PG사 다건 조회
	 *
	 * 현재 적용 중인 스마트 라우팅 제외 PG사를 조회합니다. 제외 만료 시점이 지난 PG사는 포함하지 않습니다.
	 *
	 * 대표 상점의 인증 정보로만 호출할 수 있습니다.
	 *
	 * @throws {@link GetSmartRoutingAvoidedPgProvidersError}
	 */
	getSmartRoutingAvoidedPgProviders: (
		options?: {
		}
	) => Promise<GetSmartRoutingAvoidedPgProvidersResponse>
	/**
	 * 스마트 라우팅 제외 PG사 등록
	 *
	 * 스마트 라우팅 그룹으로 요청한 결제에서 지정한 PG사를 제외하도록 등록합니다. 고객사의 모든 상점에 적용되며, 이미 등록된 PG사를 다시 등록하면 제외 만료 시점을 입력한 값으로 교체합니다.
	 *
	 * 그룹 내 모든 채널이 제외 대상이면 제외하지 않습니다.
	 *
	 * 대표 상점의 인증 정보로만 호출할 수 있습니다.
	 *
	 * @throws {@link SetSmartRoutingAvoidedPgProviderError}
	 */
	setSmartRoutingAvoidedPgProvider: (
		options: {
			/** PG사 */
			pgProvider: PgProvider,
			/**
			 * 제외 만료 시점
			 *
			 * 현재보다 이후 시점이어야 합니다. 값을 입력하지 않으면 해제할 때까지 제외합니다.
			 * (RFC 3339 date-time)
			 */
			until?: string,
		}
	) => Promise<SetSmartRoutingAvoidedPgProviderResponse>
	/**
	 * 스마트 라우팅 제외 PG사 해제
	 *
	 * 스마트 라우팅 제외 PG사를 해제합니다. 등록되어 있지 않은 PG사를 해제해도 성공합니다.
	 *
	 * 대표 상점의 인증 정보로만 호출할 수 있습니다.
	 *
	 * @throws {@link DeleteSmartRoutingAvoidedPgProviderError}
	 */
	deleteSmartRoutingAvoidedPgProvider: (
		options: {
			/** PG사 */
			pgProvider: PgProvider,
		}
	) => Promise<DeleteSmartRoutingAvoidedPgProviderResponse>
}
export class GetSmartRoutingAvoidedPgProvidersError extends SmartRoutingError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, GetSmartRoutingAvoidedPgProvidersError.prototype)
		this.name = "GetSmartRoutingAvoidedPgProvidersError"
	}
}
export class SetSmartRoutingAvoidedPgProviderError extends SmartRoutingError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, SetSmartRoutingAvoidedPgProviderError.prototype)
		this.name = "SetSmartRoutingAvoidedPgProviderError"
	}
}
export class DeleteSmartRoutingAvoidedPgProviderError extends SmartRoutingError {
	declare readonly data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }
	/** @ignore */
	constructor(data: ForbiddenError | InvalidRequestError | UnauthorizedError | { readonly type: Unrecognized }) {
		super(data)
		Object.setPrototypeOf(this, DeleteSmartRoutingAvoidedPgProviderError.prototype)
		this.name = "DeleteSmartRoutingAvoidedPgProviderError"
	}
}
