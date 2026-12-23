# io.portone:server-sdk (JVM)

## 0.25.0

### Minor Changes

- 7101a2c: API 업데이트
  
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

### Patch Changes

- 7101a2c: enum 타입 쿼리 파라미터를 API에 정의된 값으로 직렬화하도록 수정했습니다.

## 0.24.2

### Patch Changes

- 빈 문자열 경로 파라미터를 요청 전송 전에 거부하도록 수정했습니다.

## 0.24.1

### Patch Changes

- 경로 파라미터에서 `.`/`..` 세그먼트를 거부하고, 슬래시를 그대로 인코딩하도록 수정했습니다.

## 0.24.0

### Minor Changes

- B2B 거래처(Counterparty) API 추가: 거래처 생성·조회·검색·수정·삭제, 거래처 인증서 조회·등록 URL 조회·유효성 검증 (`CounterpartyClient`)
- 파트너 거래처 연동/연동 해제 API(단건·일괄) 추가
- **[Breaking]** 파트너 연동 사업자(국세청) 연동/연동 해제 API(`connectPartnerMemberCompany`, `connectBulkPartnerMemberCompany`, `disconnectPartnerMemberCompany`, `disconnectBulkPartnerMemberCompany`) 제거 — 거래처 연동 API로 대체
- 정산내역 삭제, 정산내역 기준 지급 완료 처리 API 추가
- 페이먼트월 배송 정보 등록 API(`confirmPaymentwallDelivery`) 추가
- `B2bTaxInvoiceStatus`에 `CANCEL_PENDING`, `SENDING_PENDING` 추가, `PlatformPayoutTaxInvoiceStatus`에 발행/취소/전송 대기·실패 상태 추가
- `PlatformPartnerSettlementStatus`에 `PAYOUT_EXCLUDED`, `PlatformTransferStatus`에 `PAYOUT_CONFIRMED` 추가
- **[Breaking]** `TaxInvoicesSheetField`의 `PARTNER_NAME`, `PARTNER_BRN`을 공급자/공급받는자별 필드(`SUPPLIER_COMPANY_NAME`, `RECIPIENT_BRN` 등)로 대체
- `EasyPayProvider`에 해외 간편결제 수단(`ALIPAY_HK`, `DANA`, `G_CASH`, `TRUE_MONEY`, `QRIS` 등 21종) 추가
- `PgProvider`에 `KICC_V2`, `ReconciliationPgProvider`에 `KIWOOMPAY`, `PAYMENTWALL` 추가
- 요청 본문이 비어 있을 때 직렬화하지 않도록 수정했습니다.

## 0.23.0

### Minor Changes

- 결제 취소 요청 중단 API(`stopPaymentCancellation`) 추가
- PG사 카드 프로모션 조회 API(`getPgCardPromotions`, `AdditionalFeatureClient`) 추가
- 거래대사 부가세 신고 자료 조회 API(거래/정산 기준) 추가 (`ReconciliationClient`)
- 세금계산서 다건 조회에 정렬 조건(`B2bTaxInvoiceSortInput`) 추가
- 결제 수단에 `PaymentMethodCrypto`(가상자산) 추가
- 현금영수증 발급 시 고객 식별번호 유형(`IssueCashReceiptCustomerInputIdentityNumberType`) 추가
- `DateRange`를 `platform` 패키지에서 `common` 패키지로 이동했습니다.
- 생성된 serializer의 가시성 문제를 수정했습니다.

## 0.22.0

### Minor Changes

- 수동 매입 API(`capturePayment`) 추가
- **[Breaking]** 플랫폼 정보 조회 API(`getPlatform`)와 `Platform` 타입 제거
- `Bank`에 `SUHYUP_FEDERATION`, `CardCompany`에 `SUHYUP_BANK` 추가
- 결제 시도 내역 `Trigger`에 `CHARGEBACK` 추가
- `ReconciliationPgProvider`에 `MOBILIANS`, 거래대사 간편결제사에 `KLARNA` 추가

## 0.21.1

### Patch Changes

- 내부 변경

## 0.21.0

### Minor Changes

- 빌링키 삭제 시 삭제 요청 주체(`requester`, `BillingKeyDeleteRequester`) 지정 가능

## 0.20.0

### Minor Changes

- B2B 세금계산서 API 추가: 임시 저장·수정, 정발행/즉시 정발행, 역발행 요청, 발행 승인·취소, 역발행 요청 취소·거부, 국세청 즉시 전송, 조회·다건 조회·삭제, 첨부파일 관리, 팝업/프린트/PDF URL 조회, 엑셀 다운로드, 일괄 세금계산서 조회, 파일 업로드 URL 생성 (`B2bClient`, `TaxInvoiceClient`)
- 인증 결제 수동 승인(`confirmPayment`), 빌링키 발급 수동 승인(`confirmBillingKey`), 빌링키 발급 및 초회 결제 수동 승인(`confirmBillingKeyIssueAndPay`) API 추가
- 결제 이벤트 커서 기반 대용량 다건 조회 API(`getAllPaymentEventsByCursor`) 추가
- 플랫폼 일괄 이체 내역 다건 조회 API(`BulkAccountTransferClient`) 추가
- 플랫폼 지급 건에 세금계산서·정산 내역서 정보, 이체 내역에 상태·계좌 정보 및 상세 필터 추가
- **[Breaking]** 계좌 이체 상태 타입 `Status`를 `PlatformAccountTransferStatus`로 변경
- **[Breaking]** `PlatformBulkPayoutStatus`의 `SCHEDULED`, `STOPPED`를 제거하고 `POST_PROCESS_PENDING` 추가, `PlatformBulkPayout`의 `arePayoutsGenerated`, `scheduledAt` 필드 제거
- `PlatformPartnerSettlementStatus`에 `CANCELLED`, `CONFIRMED`, `PlatformPayoutStatus`에 `CONFIRMED` 추가
- 고객 정보에 `birthMonth`, `birthDay` 필드 추가
- `ReconciliationPgProvider`에 `HECTO_EASY` 추가
- Shadow JAR 의존성 재배치(relocation) 설정을 수정했습니다.

## 0.19.2

### Patch Changes

- 내부 변경

## 0.19.1

### Patch Changes

- 내부 변경

## 0.19.0

### Minor Changes

- `additionalProperties`가 있는 스키마의 처리를 수정했습니다.

## 0.18.0

### Minor Changes

- **[Breaking]** 플랫폼 업데이트 API(`updatePlatform`) 및 관련 타입(`PlatformSettlementRule` 등) 제거
- **[Breaking]** 사업자 정보 조회 API를 `b2b`/`business` 패키지에서 `company` 패키지로 이동
- **[Breaking]** `PlatformAccountTransferType`의 `WITHDRAWAL_PARTNER_PAYOUT`, `WITHDRAWAL_REMIT`을 `WITHDRAWAL`로 통합하고, `PlatformPartnerPayoutAccountTransfer`를 `PlatformWithdrawalAccountTransfer`로 변경
- **[Breaking]** `PlatformTransferSheetField` 제거
- 편의점 결제에 `ConvenienceStoreBrand` 추가, `Locale` 타입 추가
- 정산일이 정산 시작일보다 이른 경우 `PlatformSettlementDateEarlierThanSettlementStartDateError` 에러 추가
- `EasyPayProvider`에 `AMAZONPAY`, `RAKUTENPAY`, `DBARAI`, `AUPAY`, `MERPAY` 추가
- `PgProvider`에 `INICIS_JP`, `PAYLETTER_GLOBAL`, `PgCompany`에 `PAYLETTER`, `ReconciliationPgProvider`에 `PAYPAL` 추가

## 0.17.2

### Patch Changes

- Shadow JAR에 포함된 의존성을 재배치(relocate)하도록 수정했습니다.

## 0.17.1

### Patch Changes

- kotlinx.serialization 1.7.3을 사용하고, JSON 의존성을 `api` 의존성으로 노출하도록 수정했습니다.

## 0.17.0

### Minor Changes

- 사업자 정보 다건 조회 API(`getB2bBusinessInfos`) 추가

## 0.16.0

### Minor Changes

- 본인인증 내역 다건 조회(`getIdentityVerifications`), 현금영수증 다건 조회(`getCashReceipts`) API 추가
- 파트너 연동 사업자 연동/연동 해제 API(단건·일괄) 추가
- 결제 건에 분쟁(`Dispute`) 정보 추가
- **[Breaking]** 플랫폼 정산 계산식(`PlatformSettlementFormula`) 관련 타입 및 `PlatformInvalidSettlementFormulaError` 제거
- `PgCompany`를 `billingkey` 패키지에서 `common` 패키지로 이동했습니다.
- 거래대사 간편결제사에 `OK_CASHBAG`, `BENEPIA` 추가
- `additionalProperties`가 있는 스키마의 처리를 수정했습니다.

## 0.15.0

### Minor Changes

- 결제 수단에 편의점 결제(`PaymentMethodConvenienceStore`, `CONVENIENCE_STORE`) 추가
- 결제 상품에 `link`(판매 링크) 필드 추가
- `EasyPayProvider`에 `PAYPAL`, `SMILEPAY`, `MIR`, `WECHAT`, `LINEPAY`, `KLARNA`, `GRABPAY`, `SHOPEEPAY`, `JKOPAY`, `PAYPAY` 추가
- `PgProvider`에 `EXIMBAY_V2` 추가, `PaymentWebhookTrigger`에 `DISPUTE_CREATED`, `DISPUTE_RESOLVED` 추가
- **[Breaking]** 웹훅 타입 `WebhookTransactionChargebackCreated`/`Resolved`를 `WebhookTransactionDisputeCreated`/`Resolved`로 변경

## 0.14.0

### Minor Changes

- 차지백 생성/해결 웹훅 타입 추가

## 0.13.0

### Minor Changes

- 현금영수증 발급 시 `businessRegistrationNumber`(사업자등록번호), `paymentMethod`(결제 수단) 필드 추가

## 0.12.0

### Minor Changes

- 결제 시도 내역 조회 API(`getPaymentTransactions`) 추가
- 플랫폼 설정 조회/업데이트, 사업자 상태 조회 API 추가
- 은행 정보 조회 API(`getBankInfos`) 추가
- 프로모션 할인 정책(`PromotionDiscountPolicy`), 취소 시 프로모션 복구 옵션(`PromotionRecoverOption`) 추가
- **[Breaking]** `PromotionDiscount` 계열 타입을 `PromotionSpareBudget` 계열로 변경, `RemainedAmountLessThanPromotionMinPaymentAmountError` 제거
- **[Breaking]** `PlatformAccountStatus`, `PlatformPartnerBusinessStatus`의 `VERIFYING` 등 일부 값을 제거하고 `VERIFY_ERROR` 추가
- **[Breaking]** `PlatformTransferSheetField`의 일부 컬럼 이름 변경

## 0.11.0

### Minor Changes

- 웹훅 데이터에 `storeId` 필드 추가

## 0.10.0

### Minor Changes

- `Transaction.Confirm` 웹훅 타입(`WebhookTransactionConfirm`) 추가

## 0.9.3

### Patch Changes

- Maven에 Shadow JAR를 함께 배포합니다.

## 0.9.2

### Patch Changes

- 결제 취소 대기 웹훅에 `cancellationId`가 포함되도록 수정했습니다(`WebhookTransactionCancelledCancelPending`으로 이름 변경).

## 0.9.1

### Patch Changes

- enum 직렬화를 수정했습니다.

## 0.9.0

### Minor Changes

- **[Breaking]** 전체 스키마 구조 변경: API별 예외 타입(`errors` 패키지)을 도입했습니다.

## 0.8.1

### Patch Changes

- enum 처리를 수정했습니다.

## 0.8.0

### Minor Changes

- 웹훅 페이로드 타입(`WebhookTransaction*`, `WebhookBillingKey*`) 추가

## 0.7.0

### Minor Changes

- **[Breaking]** `Future`를 반환하는 API가 `suspend` 함수가 아니도록 변경

## 0.6.0

### Minor Changes

- **[Breaking]** 분석(Analytics) API와 B2B 미리보기(`b2b-preview`) API 제거
- 거래대사 후보정(`POST_CORRECTION`) 항목 추가
- 결제 예약이 이미 있을 때 `PaymentScheduleAlreadyExistsError` 에러 추가

## 0.4.0

### Minor Changes

- 내부 구현을 `internal`로 감췄습니다.

## 0.3.0

### Minor Changes

- 최초 릴리스
