package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 고객 간편결제 하위 수단 */
@Serializable(SubscriptionCustomerEasyPayMethodTypeSerializer::class)
public sealed interface SubscriptionCustomerEasyPayMethodType {
  public val value: String
  /** 카드 */
  @Serializable(CardSerializer::class)
  public data object Card : SubscriptionCustomerEasyPayMethodType {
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
  /** 충전식 포인트 */
  @Serializable(ChargeSerializer::class)
  public data object Charge : SubscriptionCustomerEasyPayMethodType {
    override val value: String = "CHARGE"
  }
  public object ChargeSerializer : KSerializer<Charge> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Charge::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Charge = decoder.decodeString().let {
      if (it != "CHARGE") {
        throw SerializationException("Expected CHARGE")
      } else {
        return Charge
      }
    }
    override fun serialize(encoder: Encoder, value: Charge): Unit = encoder.encodeString(value.value)
  }
  /** 계좌 */
  @Serializable(TransferSerializer::class)
  public data object Transfer : SubscriptionCustomerEasyPayMethodType {
    override val value: String = "TRANSFER"
  }
  public object TransferSerializer : KSerializer<Transfer> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Transfer::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Transfer = decoder.decodeString().let {
      if (it != "TRANSFER") {
        throw SerializationException("Expected TRANSFER")
      } else {
        return Transfer
      }
    }
    override fun serialize(encoder: Encoder, value: Transfer): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionCustomerEasyPayMethodType
}


public object SubscriptionCustomerEasyPayMethodTypeSerializer : KSerializer<SubscriptionCustomerEasyPayMethodType> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionCustomerEasyPayMethodType::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionCustomerEasyPayMethodType {
    val value = decoder.decodeString()
    return when (value) {
      "CARD" -> SubscriptionCustomerEasyPayMethodType.Card
      "CHARGE" -> SubscriptionCustomerEasyPayMethodType.Charge
      "TRANSFER" -> SubscriptionCustomerEasyPayMethodType.Transfer
      else -> SubscriptionCustomerEasyPayMethodType.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionCustomerEasyPayMethodType): Unit = encoder.encodeString(value.value)
}
