package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 결제 건이 존재하지 않는 경우 */
@Serializable
@SerialName("PAYMENT_NOT_FOUND")
internal data class PaymentNotFoundError(
  override val message: String? = null,
) : AcceptEscrowCancellationError.Recognized, ApplyEscrowLogisticsError.Recognized, CancelPaymentError.Recognized, CapturePaymentError.Recognized, CloseVirtualAccountError.Recognized, ConfirmEscrowError.Recognized, ConfirmPaymentError.Recognized, ConfirmPaymentwallDeliveryError.Recognized, GetEscrowDeliveryError.Recognized, GetEscrowDetailsError.Recognized, GetPaymentError.Recognized, GetPaymentTransactionsError.Recognized, ModifyEscrowDeliveryError.Recognized, ModifyEscrowLogisticsError.Recognized, RegisterEscrowDeliveryError.Recognized, RegisterStoreReceiptError.Recognized, ResendEscrowConfirmationError.Recognized, ResendWebhookError.Recognized, StopPaymentCancellationError.Recognized


