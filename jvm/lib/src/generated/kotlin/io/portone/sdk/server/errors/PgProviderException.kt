package io.portone.sdk.server.errors

import io.portone.sdk.server.errors.PgProviderError
import java.lang.Exception
import kotlin.String


/** PG사에서 오류를 전달한 경우 */
public class PgProviderException internal constructor(
  cause: PgProviderError
) : PortOneException(cause.message), AcceptEscrowCancellationException, ApplyEscrowLogisticsException, CancelCashReceiptException, CancelPaymentException, CapturePaymentException, CloseVirtualAccountException, ConfirmBillingKeyException, ConfirmBillingKeyIssueAndPayException, ConfirmEscrowException, ConfirmIdentityVerificationException, ConfirmPaymentException, DeleteBillingKeyException, GetEscrowDeliveryException, GetEscrowDetailsException, GetPgCardPromotionsException, IssueBillingKeyException, IssueCashReceiptException, ModifyEscrowDeliveryException, ModifyEscrowLogisticsException, PayInstantlyException, PayWithBillingKeyException, RegisterEscrowDeliveryException, RegisterStoreReceiptException, ResendEscrowConfirmationException, ResendIdentityVerificationException, SendIdentityVerificationException, StopPaymentCancellationException {
  public val pgCode: String = cause.pgCode
  public val pgMessage: String = cause.pgMessage
}
