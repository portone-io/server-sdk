/**
 * 구독 인보이스 결제 실패 사유 분류
 *
 * 결제사 실패 메시지를 단어로 묶은 것입니다.
 */
export type SubscriptionInvoicePaymentFailureReason =
	/**
	 * 잔액 부족·한도 초과
	 *
	 * 결제사마다 둘을 구분하지 않는 곳이 있어 하나로 묶습니다.
	 */
	| "INSUFFICIENT_FUNDS_OR_LIMIT_EXCEEDED"
	/**
	 * 이용 불가 카드
	 *
	 * 정지·도난·분실·해지·연체·미등록 등 그 카드로는 결제할 수 없는 상태입니다.
	 */
	| "CARD_UNAVAILABLE"
	/** 카드 유효기간 오류 */
	| "CARD_EXPIRED"
	/**
	 * 카드사 거절
	 *
	 * 카드사 거절, 카드사 문의 요망, 사기 거래 의심입니다.
	 */
	| "DECLINED"
	/**
	 * 기타
	 *
	 * 카드 정보 오류, 가맹점 설정, 은행 점검, 최소 금액 미달 등 위에 들지 않는 실패입니다.
	 */
	| "OTHER"
	| string & {}
