package io.portone.sdk.server.errors

import kotlin.String
import kotlinx.serialization.SerialName
import kotlinx.serialization.Serializable

/** 결제가 완료되지 않은 경우 */
@Serializable
@SerialName("PAYMENT_NOT_PAID")
internal data class PaymentNotPaidError(
  override val message: String? = null,
) : AcceptEscrowCancellationError.Recognized, ApplyEscrowLogisticsError.Recognized, CancelPaymentError.Recognized, CapturePaymentError.Recognized, ConfirmEscrowError.Recognized, GetEscrowDeliveryError.Recognized, GetEscrowDetailsError.Recognized, ModifyEscrowDeliveryError.Recognized, ModifyEscrowLogisticsError.Recognized, RegisterEscrowDeliveryError.Recognized, RegisterStoreReceiptError.Recognized, ResendEscrowConfirmationError.Recognized


