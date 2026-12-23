package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 결제 수단 */
@Serializable(SubscriptionInvoiceMethodSerializer::class)
public sealed interface SubscriptionInvoiceMethod {
  public val value: String
  /** 카드 빌링키 */
  @Serializable(CardBillingSerializer::class)
  public data object CardBilling : SubscriptionInvoiceMethod {
    override val value: String = "CARD_BILLING"
  }
  public object CardBillingSerializer : KSerializer<CardBilling> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(CardBilling::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): CardBilling = decoder.decodeString().let {
      if (it != "CARD_BILLING") {
        throw SerializationException("Expected CARD_BILLING")
      } else {
        return CardBilling
      }
    }
    override fun serialize(encoder: Encoder, value: CardBilling): Unit = encoder.encodeString(value.value)
  }
  /** 페이팔 빌링키 */
  @Serializable(PaypalBillingSerializer::class)
  public data object PaypalBilling : SubscriptionInvoiceMethod {
    override val value: String = "PAYPAL_BILLING"
  }
  public object PaypalBillingSerializer : KSerializer<PaypalBilling> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(PaypalBilling::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): PaypalBilling = decoder.decodeString().let {
      if (it != "PAYPAL_BILLING") {
        throw SerializationException("Expected PAYPAL_BILLING")
      } else {
        return PaypalBilling
      }
    }
    override fun serialize(encoder: Encoder, value: PaypalBilling): Unit = encoder.encodeString(value.value)
  }
  /** 간편결제 빌링키 */
  @Serializable(EasyPayBillingSerializer::class)
  public data object EasyPayBilling : SubscriptionInvoiceMethod {
    override val value: String = "EASY_PAY_BILLING"
  }
  public object EasyPayBillingSerializer : KSerializer<EasyPayBilling> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(EasyPayBilling::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): EasyPayBilling = decoder.decodeString().let {
      if (it != "EASY_PAY_BILLING") {
        throw SerializationException("Expected EASY_PAY_BILLING")
      } else {
        return EasyPayBilling
      }
    }
    override fun serialize(encoder: Encoder, value: EasyPayBilling): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceMethod
}


public object SubscriptionInvoiceMethodSerializer : KSerializer<SubscriptionInvoiceMethod> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceMethod::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceMethod {
    val value = decoder.decodeString()
    return when (value) {
      "CARD_BILLING" -> SubscriptionInvoiceMethod.CardBilling
      "PAYPAL_BILLING" -> SubscriptionInvoiceMethod.PaypalBilling
      "EASY_PAY_BILLING" -> SubscriptionInvoiceMethod.EasyPayBilling
      else -> SubscriptionInvoiceMethod.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceMethod): Unit = encoder.encodeString(value.value)
}
