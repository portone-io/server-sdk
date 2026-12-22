package io.portone.sdk.server.subscription.invoice

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.JsonClassDiscriminator
import kotlinx.serialization.json.JsonContentPolymorphicSerializer
import kotlinx.serialization.json.JsonElement
import kotlinx.serialization.json.contentOrNull
import kotlinx.serialization.json.jsonObject
import kotlinx.serialization.json.jsonPrimitive

@Serializable(SubscriptionInvoiceItemFormSerializer::class)
public sealed interface SubscriptionInvoiceItemForm {
  @Serializable
  @JsonClassDiscriminator("type")
  /** 현재 SDK 버전에서 처리 가능한 응답을 나타냅니다. */
  public sealed interface Recognized : SubscriptionInvoiceItemForm {
    /** 수량 */
    public val quantity: Int
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @Serializable
  public data object Unrecognized : SubscriptionInvoiceItemForm
}


public object SubscriptionInvoiceItemFormSerializer : JsonContentPolymorphicSerializer<SubscriptionInvoiceItemForm>(SubscriptionInvoiceItemForm::class) {
  override fun selectDeserializer(element: JsonElement): KSerializer<out SubscriptionInvoiceItemForm> =
    when (element.jsonObject["type"]?.jsonPrimitive?.contentOrNull) {
      "CUSTOM" -> SubscriptionInvoiceItemFormCustom.serializer()
      "PRODUCT" -> SubscriptionInvoiceItemFormProduct.serializer()
      else -> SubscriptionInvoiceItemForm.Unrecognized.serializer()
    }
}
