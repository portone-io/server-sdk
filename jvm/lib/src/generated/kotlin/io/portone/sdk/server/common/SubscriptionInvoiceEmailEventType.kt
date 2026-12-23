package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 인보이스 메일 유형 */
@Serializable(SubscriptionInvoiceEmailEventTypeSerializer::class)
public sealed interface SubscriptionInvoiceEmailEventType {
  public val value: String
  /** 결제 완료 */
  @Serializable(PaidSerializer::class)
  public data object Paid : SubscriptionInvoiceEmailEventType {
    override val value: String = "PAID"
  }
  public object PaidSerializer : KSerializer<Paid> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Paid::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Paid = decoder.decodeString().let {
      if (it != "PAID") {
        throw SerializationException("Expected PAID")
      } else {
        return Paid
      }
    }
    override fun serialize(encoder: Encoder, value: Paid): Unit = encoder.encodeString(value.value)
  }
  /** 환불 */
  @Serializable(RefundedSerializer::class)
  public data object Refunded : SubscriptionInvoiceEmailEventType {
    override val value: String = "REFUNDED"
  }
  public object RefundedSerializer : KSerializer<Refunded> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Refunded::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Refunded = decoder.decodeString().let {
      if (it != "REFUNDED") {
        throw SerializationException("Expected REFUNDED")
      } else {
        return Refunded
      }
    }
    override fun serialize(encoder: Encoder, value: Refunded): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceEmailEventType
}


public object SubscriptionInvoiceEmailEventTypeSerializer : KSerializer<SubscriptionInvoiceEmailEventType> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceEmailEventType::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceEmailEventType {
    val value = decoder.decodeString()
    return when (value) {
      "PAID" -> SubscriptionInvoiceEmailEventType.Paid
      "REFUNDED" -> SubscriptionInvoiceEmailEventType.Refunded
      else -> SubscriptionInvoiceEmailEventType.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceEmailEventType): Unit = encoder.encodeString(value.value)
}
