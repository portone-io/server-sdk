package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(SubscriptionInvoiceEventDetailSerializer::class)
public sealed interface SubscriptionInvoiceEventDetail {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : SubscriptionInvoiceEventDetail {
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : SubscriptionInvoiceEventDetail
}


public object SubscriptionInvoiceEventDetailSerializer : JsonContentPolymorphicSerializer<SubscriptionInvoiceEventDetail>(SubscriptionInvoiceEventDetail::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out SubscriptionInvoiceEventDetail> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "CANCELED" -> SubscriptionInvoiceEventCanceled.serializer()
      "INVOICE_EMAIL_FAILED" -> SubscriptionInvoiceEventInvoiceEmailFailed.serializer()
      "INVOICE_EMAIL_SENT" -> SubscriptionInvoiceEventInvoiceEmailSent.serializer()
      "PAYMENT_FAILED" -> SubscriptionInvoiceEventPaymentFailed.serializer()
      "PAYMENT_METHOD_CHANGED" -> SubscriptionInvoiceEventPaymentMethodChanged.serializer()
      "PAYMENT_REFUNDED" -> SubscriptionInvoiceEventPaymentRefunded.serializer()
      "PAYMENT_SUCCEEDED" -> SubscriptionInvoiceEventPaymentSucceeded.serializer()
      "SETTLED_MANUALLY" -> SubscriptionInvoiceEventSettledManually.serializer()
      "ZERO_AMOUNT_PAID" -> SubscriptionInvoiceEventZeroAmountPaid.serializer()
      else -> SubscriptionInvoiceEventDetail.Unrecognized.serializer()
    }
}
