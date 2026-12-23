---
"@portone/server-sdk-jvm": minor
---

API 업데이트

- 구독(Subscription) API 추가: 구독 고객(`/customers`), 구독 상품(`/products`), 구독 할인(`/discounts`), 구독(`/subscriptions`), 구독 인보이스(`/invoices`), 인보이스 메일 템플릿(`/invoice-email-templates`) 관리 및 집계 조회
- 결제 세션 API 추가: 결제 세션 생성/조회/종료 (`/payment-sessions`)
- 체크아웃 프로필 결제 수단 목록 조회 API 추가 (`GET /checkout-profiles/evaluate`)
- 스마트 라우팅 제외 PG사 조회/등록/해제 API 추가 (`/smart-routing/avoided-pg-providers`)
- 본인인증 삭제 API 추가 (`DELETE /identity-verifications/{identityVerificationId}`)
- 결제 건에 `cashReceiptIssuanceStatus`(현금영수증 발행여부), `receiptUrlWithoutAuthentication`(본인인증 없이 열람 가능한 영수증 URL) 필드 추가
- 결제 취소 건에 `kcpCouponDiscountAmount` 필드 추가, 성공한 취소 건에 `receiptUrlWithoutAuthentication` 필드 추가
- 결제 취소 시 `MaxCancelCountReachedException` 에러 추가
- 페이먼트월 배송 정보 등록 시 `ForbiddenException` 에러 추가
- 수기 정산건 생성 시 `PlatformNegativeAmountNotAllowedException` 에러 추가
- 플랫폼 설정에 `manualSettlementPerTransfer` 필드 추가
- `CashReceiptInput`에 `customerIdentityNumberType` 필드 추가
- `PgProvider`에 `INNOPAY`, `HECTO_GLOBAL`, `PAYLETTER` 추가, `PgCompany`에 `INNOPAY` 추가
- `EasyPayProvider`에 `GOOGLE_PAY`, `ROCKET_PAY` 추가
- `ReconciliationPgProvider`에 `INNOPAY`, `GALAXIA`, `KOMOJU`, `GRAB`, `ATOME`, `PAYME`, `INICIS_JP`, `PAYLETTER` 추가
- `PaymentScheduleSortBy`에 `STATUS_TIMESTAMP` 추가
- **[Breaking]** `IssueCashReceiptCustomerInputIdentityNumberType`을 `io.portone.sdk.server.payment.cashreceipt`에서 `io.portone.sdk.server.common`으로 이동
