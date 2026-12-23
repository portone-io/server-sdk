import type { Map_String } from "./../common/Map_String"
/** 함께 등록할 구독 고객 정보 */
export type SubscriptionPreRegisterCustomerInput = {
	/**
	 * 고객 아이디
	 *
	 * 미입력 시 새 고객으로 등록하고 아이디를 자동 생성합니다. 입력한 아이디의 고객이 있으면 그 고객을 갱신합니다.
	 */
	id?: string
	/**
	 * 고객명
	 *
	 * 신규 고객이면 필수입니다.
	 */
	name?: string
	/** 이메일 */
	email?: string
	/** 휴대폰 번호 */
	phoneNumber?: string
	/** 사업자등록번호 */
	businessRegistrationNumber?: string
	/**
	 * 사용자 정의 데이터
	 *
	 * 입력한 값으로 전체를 교체합니다.
	 */
	metadata?: Map_String
	/**
	 * 메모
	 *
	 * 고객사 내부 메모입니다.
	 */
	memo?: string
}
