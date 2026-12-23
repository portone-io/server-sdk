package io.portone.sdk.server.subscription.invoiceemailtemplate

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(SubscriptionInvoiceEmailFromEmailSerializer::class)
public sealed interface SubscriptionInvoiceEmailFromEmail {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : SubscriptionInvoiceEmailFromEmail {
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : SubscriptionInvoiceEmailFromEmail
}


public object SubscriptionInvoiceEmailFromEmailSerializer : JsonContentPolymorphicSerializer<SubscriptionInvoiceEmailFromEmail>(SubscriptionInvoiceEmailFromEmail::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out SubscriptionInvoiceEmailFromEmail> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "COMPANY" -> SubscriptionInvoiceEmailFromEmailCompany.serializer()
      "PORTONE" -> SubscriptionInvoiceEmailFromEmailPortone.serializer()
      else -> SubscriptionInvoiceEmailFromEmail.Unrecognized.serializer()
    }
}
