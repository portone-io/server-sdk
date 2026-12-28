# portone-server-sdk (Python)

## 0.23.0

### Minor Changes

- 6bf6e80: Python SDK 개발 환경의 uv.lock에서 certifi를 2026.11.20으로 업데이트하고 Python 3.10 이상에서 AnyIO를 4.16.0으로 업데이트했습니다. Python 3.9에서는 AnyIO 4.12.1을 유지합니다.

## 0.22.0

### Minor Changes

- 7101a2c: API 업데이트
  
  - 구독(Subscription) API 추가: 구독 고객(`/customers`), 구독 상품(`/products`), 구독 할인(`/discounts`), 구독(`/subscriptions`), 구독 인보이스(`/invoices`), 인보이스 메일 템플릿(`/invoice-email-templates`) 관리 및 집계 조회
  - 결제 세션 API 추가: 결제 세션 생성/조회/종료 (`/payment-sessions`)
  - 체크아웃 프로필 결제 수단 목록 조회 API 추가 (`GET /checkout-profiles/evaluate`)
  - 스마트 라우팅 제외 PG사 조회/등록/해제 API 추가 (`/smart-routing/avoided-pg-providers`)
  - 본인인증 삭제 API 추가 (`DELETE /identity-verifications/{identityVerificationId}`)
  - 결제 건에 `cash_receipt_issuance_status`(현금영수증 발행여부), `receipt_url_without_authentication`(본인인증 없이 열람 가능한 영수증 URL) 필드 추가
  - 결제 취소 건에 `kcp_coupon_discount_amount` 필드 추가, 성공한 취소 건에 `receipt_url_without_authentication` 필드 추가
  - 결제 취소 시 `MaxCancelCountReachedError` 에러 추가
  - 페이먼트월 배송 정보 등록 시 `ForbiddenError` 에러 추가
  - 수기 정산건 생성 시 `PlatformNegativeAmountNotAllowedError` 에러 추가
  - 플랫폼 설정에 `manual_settlement_per_transfer` 필드 추가
  - `CashReceiptInput`에 `customer_identity_number_type` 필드 추가
  - `PgProvider`에 `INNOPAY`, `HECTO_GLOBAL`, `PAYLETTER` 추가, `PgCompany`에 `INNOPAY` 추가
  - `EasyPayProvider`에 `GOOGLE_PAY`, `ROCKET_PAY` 추가
  - `ReconciliationPgProvider`에 `INNOPAY`, `GALAXIA`, `KOMOJU`, `GRAB`, `ATOME`, `PAYME`, `INICIS_JP`, `PAYLETTER` 추가
  - `PaymentScheduleSortBy`에 `STATUS_TIMESTAMP` 추가
  - **[Breaking]** `IssueCashReceiptCustomerInputIdentityNumberType`을 `portone_server_sdk.payment.cash_receipt`에서 `portone_server_sdk.common`으로 이동

## 0.21.2

### Patch Changes

- 비어 있는 경로 파라미터로 API를 호출하면 요청을 보내기 전에 에러를 발생시키도록 수정했습니다.

## 0.21.1

### Patch Changes

- 경로 파라미터에 `.`, `..` 세그먼트를 거부하고, 경로 파라미터의 `/`를 보존하도록 수정했습니다.

## 0.21.0

### Minor Changes

- B2B 거래처(Counterparty) API 추가: 거래처 생성·조회·검색·수정·삭제(`/b2b/counterparties`) 및 거래처 인증서 조회·등록 URL 조회·유효성 검증
- **[Breaking]** 파트너 연동 사업자(국세청) 연동/해제 API(`/platform/partners/member-company-connect`, `member-company-disconnect`)를 제거하고 거래처 연동/해제 API(`/platform/partners/counterparty-connect`, `counterparty-disconnect`, 일괄 포함)로 대체
- 정산내역 일괄 지급 완료 처리(`/platform/partner-settlements/complete-payout`), 정산내역 삭제(`/platform/partner-settlements/delete`) API 추가
- 페이먼트월 배송 정보 등록 API(`/paymentwall/delivery/confirm`) 추가
- 결제·빌링키 발급·승인·삭제 요청에 `skipWebhook`(웹훅 생략 여부) 옵션 추가
- 결제 건 및 결제 이벤트에 `origin`(결제 출처 정보) 필드, 할부 정보에 `isInterestFreeFromMerchant` 필드 추가
- 수기·주문·주문 취소 정산건 생성 시 정산건 아이디(`id`) 지정 기능 및 `PlatformTransferIdAlreadyUsedError` 에러 추가
- 세금계산서 작성 시 거래처 사용(`counterpartyId`, `createRecipientCounterparty` 등) 지원, 세금계산서 상태 `CANCEL_PENDING`, `SENDING_PENDING` 추가
- **[Breaking]** `TaxInvoicesSheetField`에서 `PARTNER_NAME`, `PARTNER_BRN` 제거(공급자/공급받는자별 컬럼으로 대체)
- `EasyPayProvider`에 동남아 등 해외 간편결제사(`KPLUS`, `DANA`, `G_CASH`, `QRIS` 등) 추가, `PgProvider`에 `KICC_V2` 추가

## 0.20.0

### Minor Changes

- 결제 취소 요청 취소 API(`/payments/{paymentId}/cancellations/{cancellationId}/stop`) 추가
- PG사 카드 프로모션 조회 API(`/payment-gateways/card-promotion`) 추가
- 거래대사 부가세 내역 조회 API(정산일 기준, 거래일 기준) 추가
- 결제 취소 시 `refundEmail`, `skipWebhook` 옵션, 수기 결제 시 `bypass` 파라미터 추가
- 결제 건에 `cancellations`(결제 취소 요청 내역), 본인인증 건에 `pgTxId` 필드 추가
- 현금영수증 발급 시 고객 식별값 유형(`identityNumberType`) 지정 기능 추가
- 세금계산서 다건 조회 시 정렬 조건(`sort`) 추가
- 암호화폐 결제수단(`PaymentMethodCrypto`, `CRYPTO`) 및 `ASYNC_PAY_PENDING` 웹훅 트리거 추가
- `PgProvider`에 `MOBILIANS_V2`, `TRIPLE_A`, `EasyPayProvider`에 `MONEYTREE` 추가
- **[Breaking]** `DateRange` 타입을 `platform`에서 `common` 모듈로 이동

## 0.19.0

### Minor Changes

- 수동 매입 API(`/payments/{paymentId}/capture`) 추가
- 플랫폼 API 전반에 테스트 모드 여부(`test`) 파라미터 추가
- **[Breaking]** 플랫폼 정보 조회 API(`GET /platform`) 제거
- `Bank`에 `SUHYUP_FEDERATION`, `CardCompany`에 `SUHYUP_BANK` 추가

## 0.18.0

### Minor Changes

- 빌링키 삭제 시 삭제 요청 주체(`requester`) 파라미터 추가

## 0.17.0

### Minor Changes

- B2B 세금계산서 API 추가: 임시저장·발행·역발행 요청·취소·거부·국세청 전송·첨부파일·조회 및 엑셀 다운로드, 일괄 세금계산서 조회
- 인증 결제 수동 승인(`/payments/{paymentId}/confirm`), 빌링키 발급 수동 승인(`/billing-keys/confirm`), 빌링키 발급 및 초회 결제 수동 승인(`/billing-keys/confirm-issue-and-pay`) API 추가
- 결제 이벤트 커서 기반 대용량 다건 조회 API(`/payment-events-by-cursor`) 추가
- 일괄 이체 내역 다건 조회 API(`/platform/bulk-account-transfers`) 추가
- 지급·이체 내역에 세금계산서·정산 내역서 상태, 계좌 이체 상태 등 필드와 필터 추가
- **[Breaking]** `PlatformBulkPayoutStatus`에서 `SCHEDULED`, `STOPPED` 제거 및 `POST_PROCESS_PENDING` 추가, `PlatformBulkPayout`에서 `arePayoutsGenerated`, `scheduledAt` 필드 제거

## 0.16.2

### Patch Changes

- 요청 타임아웃이 동기 요청에도 적용되도록 수정했습니다.

## 0.16.0

### Minor Changes

- 플랫폼 정산 관련 필드 추가: 정산 면세 금액(`settlementTaxFreeAmount`), 정산일(`settlementDate`), 지급 상세 금액(공급가액·면세·부가세 등)
- 빌링키 결제 시 결제 언어(`locale`) 지정 기능 추가
- 편의점 결제 상세 정보에 브랜드·확인번호·접수번호·결제 마감 시간 필드 추가
- 플랫폼 설정에 중복 정산 지원, 공휴일 정산일 조정, 원천징수세 차감, 정산 금액 취급 기준 항목 추가
- `PgProvider`에 `INICIS_JP`, `PAYLETTER_GLOBAL`, `EasyPayProvider`에 `AMAZONPAY`, `RAKUTENPAY` 등 추가
- **[Breaking]** 플랫폼 업데이트 API(`PATCH /platform`) 제거
- **[Breaking]** B2B 사업자 정보 조회 API 제거
- **[Breaking]** 계좌 이체 유형 `WITHDRAWAL_PARTNER_PAYOUT`, `WITHDRAWAL_REMIT`을 `WITHDRAWAL`로 통합, `PlatformOrderSettlementAmount`의 `taxFree`, `supply` 필드 제거

## 0.15.2

### Patch Changes

- 내부 변경

## 0.15.1

### Patch Changes

- 내부 변경

## 0.15.0

### Minor Changes

- B2B 사업자 정보 조회 API(`/b2b/companies/business-info`) 추가

## 0.14.1

### Patch Changes

- 리스트 타입 값의 직렬화 오류를 수정했습니다.

## 0.14.0

### Minor Changes

- 본인인증 내역 다건 조회(`/identity-verifications`), 현금영수증 다건 조회(`/cash-receipts`) API 추가
- 파트너 연동 사업자 연동/연동 해제 API(일괄 포함) 추가
- 결제 완료 건에 `disputes`(분쟁 목록), 본인인증 건에 `version` 필드, 현금영수증에 `statusUpdatedAt` 필드 추가
- **[Breaking]** 플랫폼 정산 계산식(`settlementFormula`, `roundType`) 관련 필드와 타입 제거
- `additionalProperties` 처리 오류를 수정했습니다.

## 0.13.0

### Minor Changes

- 편의점 결제수단(`PaymentMethodConvenienceStore`, `CONVENIENCE_STORE`) 추가
- 결제 상품에 `link`(판매 링크) 필드 추가
- `PaymentWebhookTrigger`에 `DISPUTE_CREATED`, `DISPUTE_RESOLVED` 추가
- `EasyPayProvider`에 `PAYPAL`, `WECHAT`, `LINEPAY` 등, `PgProvider`에 `EXIMBAY_V2` 추가

## 0.12.0

### Minor Changes

- 새 웹훅 유형 지원 추가

## 0.11.0

### Minor Changes

- 현금영수증 발급 시 `businessRegistrationNumber`, `paymentMethod` 필드 추가

## 0.10.0

### Minor Changes

- 플랫폼 사업자 조회(`/platform/companies/{businessRegistrationNumber}/state`), 플랫폼 설정 조회·업데이트(`/platform/setting`) API 추가
- 결제 시도 내역 조회 API(`/payments/{paymentId}/transactions`) 추가
- 빌링키 삭제 시 `reason` 파라미터 추가
- 결제 취소 시 `promotionDiscountRetainOption` 옵션 및 프로모션 관련 에러 추가
- **[Breaking]** 카드 프로모션의 할인 정보를 `discountPolicy`, `recoverOption`으로 변경(`discountType`, `minPaymentAmount` 제거)
- 결제 취소 내역에 `trigger`(취소 요청 경로), 결제 대기 건에 `transactionId`, 계좌이체 결제수단에 `accountNumber` 필드 추가
- 파트너 생성·수정 시 사업자 조회 검증 아이디(`companyVerificationId`) 및 연동 사업자 관련 에러 추가
- 파트너 필터에 계좌 상태·사업자 상태·유형·과세 유형·연동 상태 조건 추가
- **[Breaking]** `PlatformAccountStatus`에서 `VERIFYING`, `EXPIRED`, `PlatformPartnerBusinessStatus`에서 `VERIFY_FAILED`, `VERIFYING` 제거(`VERIFY_ERROR` 추가)
- **[Breaking]** `PlatformTransferSheetField`의 정산 금액·과세 유형 컬럼 일부 제거 및 파트너 기준 컬럼으로 대체

## 0.9.0

### Minor Changes

- 웹훅 데이터에 `storeId` 필드 추가

## 0.8.0

### Minor Changes

- `WebhookTransactionConfirm` 웹훅 추가

## 0.7.1

### Patch Changes

- `WebhookTransactionCancelPending`에 `cancellationId` 필드가 누락된 문제를 수정했습니다.

## 0.7.0

### Minor Changes

- **[Breaking]** 전체 스키마 구조 변경: API별 에러 타입을 각 모듈의 `errors` 하위로 분리

## 0.6.0

### Minor Changes

- 웹훅 스키마 추가

## 0.5.2

### Patch Changes

- 경로 파라미터를 URL 인코딩하도록 수정했습니다.

## 0.5.1

### Patch Changes

- 요청 본문 생성 시 tuple로 처리되던 버그를 수정했습니다.

## 0.5.0

### Minor Changes

- **[Breaking]** 분석(Analytics), B2B API 제거
- 즉시 결제·빌링키 결제 시 `PaymentScheduleAlreadyExistsError` 에러 추가
- 할인 분담 정책 예약 시 `PlatformArchivedDiscountSharePolicyError` 에러 추가

## 0.3.0

### Minor Changes

- 최초 릴리스
