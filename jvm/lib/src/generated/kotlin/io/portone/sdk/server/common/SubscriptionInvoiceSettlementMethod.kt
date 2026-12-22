package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 수동 완납 방법 */
@Serializable(SubscriptionInvoiceSettlementMethodSerializer::class)
public sealed interface SubscriptionInvoiceSettlementMethod {
  public val value: String
  /** 계좌 입금 확인 */
  @Serializable(BankTransferSerializer::class)
  public data object BankTransfer : SubscriptionInvoiceSettlementMethod {
    override val value: String = "BANK_TRANSFER"
  }
  public object BankTransferSerializer : KSerializer<BankTransfer> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(BankTransfer::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): BankTransfer = decoder.decodeString().let {
      if (it != "BANK_TRANSFER") {
        throw SerializationException("Expected BANK_TRANSFER")
      } else {
        return BankTransfer
      }
    }
    override fun serialize(encoder: Encoder, value: BankTransfer): Unit = encoder.encodeString(value.value)
  }
  /** 현장 카드 결제 확인 */
  @Serializable(CardSerializer::class)
  public data object Card : SubscriptionInvoiceSettlementMethod {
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
  /**
   * 기타
   *
   * 내용은 메모에 남깁니다.
   */
  @Serializable(OtherSerializer::class)
  public data object Other : SubscriptionInvoiceSettlementMethod {
    override val value: String = "OTHER"
  }
  public object OtherSerializer : KSerializer<Other> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Other::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Other = decoder.decodeString().let {
      if (it != "OTHER") {
        throw SerializationException("Expected OTHER")
      } else {
        return Other
      }
    }
    override fun serialize(encoder: Encoder, value: Other): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceSettlementMethod
}


public object SubscriptionInvoiceSettlementMethodSerializer : KSerializer<SubscriptionInvoiceSettlementMethod> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceSettlementMethod::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceSettlementMethod {
    val value = decoder.decodeString()
    return when (value) {
      "BANK_TRANSFER" -> SubscriptionInvoiceSettlementMethod.BankTransfer
      "CARD" -> SubscriptionInvoiceSettlementMethod.Card
      "OTHER" -> SubscriptionInvoiceSettlementMethod.Other
      else -> SubscriptionInvoiceSettlementMethod.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceSettlementMethod): Unit = encoder.encodeString(value.value)
}
