package io.portone.sdk.server.subscription.customer

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 고객 결제수단 조건 */
@Serializable(SubscriptionCustomerPaymentMethodFilterSerializer::class)
public sealed interface SubscriptionCustomerPaymentMethodFilter {
  public val value: String
  /** 카드 */
  @Serializable(CardSerializer::class)
  public data object Card : SubscriptionCustomerPaymentMethodFilter {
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
  public data object Paypal : SubscriptionCustomerPaymentMethodFilter {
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
  public data object EasyPay : SubscriptionCustomerPaymentMethodFilter {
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
  /**
   * 결제수단 없음
   *
   * 현재 빌링키가 없는 고객입니다.
   */
  @Serializable(NoneSerializer::class)
  public data object None : SubscriptionCustomerPaymentMethodFilter {
    override val value: String = "NONE"
  }
  public object NoneSerializer : KSerializer<None> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(None::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): None = decoder.decodeString().let {
      if (it != "NONE") {
        throw SerializationException("Expected NONE")
      } else {
        return None
      }
    }
    override fun serialize(encoder: Encoder, value: None): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionCustomerPaymentMethodFilter
}


public object SubscriptionCustomerPaymentMethodFilterSerializer : KSerializer<SubscriptionCustomerPaymentMethodFilter> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionCustomerPaymentMethodFilter::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionCustomerPaymentMethodFilter {
    val value = decoder.decodeString()
    return when (value) {
      "CARD" -> SubscriptionCustomerPaymentMethodFilter.Card
      "PAYPAL" -> SubscriptionCustomerPaymentMethodFilter.Paypal
      "EASY_PAY" -> SubscriptionCustomerPaymentMethodFilter.EasyPay
      "NONE" -> SubscriptionCustomerPaymentMethodFilter.None
      else -> SubscriptionCustomerPaymentMethodFilter.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionCustomerPaymentMethodFilter): Unit = encoder.encodeString(value.value)
}
