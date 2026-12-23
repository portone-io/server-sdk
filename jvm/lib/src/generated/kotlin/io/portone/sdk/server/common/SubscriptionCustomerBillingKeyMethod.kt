package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 고객 빌링키 결제수단 */
@Serializable(SubscriptionCustomerBillingKeyMethodSerializer::class)
public sealed interface SubscriptionCustomerBillingKeyMethod {
  public val value: String
  /** 카드 */
  @Serializable(CardSerializer::class)
  public data object Card : SubscriptionCustomerBillingKeyMethod {
    override val value: String = "CARD"
  }
  public object CardSerializer : KSerializer<Card> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Card::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Card = decoder.decodeString().let {
      if (it != "CARD") {
        throw SerializationException("Expected CARD")
      } else {
        return Card
      }
    }
    override fun serialize(encoder: Encoder, value: Card): Unit = encoder.encodeString(value.value)
  }
  /** 페이팔 */
  @Serializable(PaypalSerializer::class)
  public data object Paypal : SubscriptionCustomerBillingKeyMethod {
    override val value: String = "PAYPAL"
  }
  public object PaypalSerializer : KSerializer<Paypal> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Paypal::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Paypal = decoder.decodeString().let {
      if (it != "PAYPAL") {
        throw SerializationException("Expected PAYPAL")
      } else {
        return Paypal
      }
    }
    override fun serialize(encoder: Encoder, value: Paypal): Unit = encoder.encodeString(value.value)
  }
  /** 간편결제 */
  @Serializable(EasyPaySerializer::class)
  public data object EasyPay : SubscriptionCustomerBillingKeyMethod {
    override val value: String = "EASY_PAY"
  }
  public object EasyPaySerializer : KSerializer<EasyPay> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(EasyPay::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): EasyPay = decoder.decodeString().let {
      if (it != "EASY_PAY") {
        throw SerializationException("Expected EASY_PAY")
      } else {
        return EasyPay
      }
    }
    override fun serialize(encoder: Encoder, value: EasyPay): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionCustomerBillingKeyMethod
}


public object SubscriptionCustomerBillingKeyMethodSerializer : KSerializer<SubscriptionCustomerBillingKeyMethod> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionCustomerBillingKeyMethod::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionCustomerBillingKeyMethod {
    val value = decoder.decodeString()
    return when (value) {
      "CARD" -> SubscriptionCustomerBillingKeyMethod.Card
      "PAYPAL" -> SubscriptionCustomerBillingKeyMethod.Paypal
      "EASY_PAY" -> SubscriptionCustomerBillingKeyMethod.EasyPay
      else -> SubscriptionCustomerBillingKeyMethod.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionCustomerBillingKeyMethod): Unit = encoder.encodeString(value.value)
}
