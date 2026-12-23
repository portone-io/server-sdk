package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 상태 */
@Serializable(SubscriptionInvoiceStatusSerializer::class)
public sealed interface SubscriptionInvoiceStatus {
  public val value: String
  /**
   * 결제 결과 대기 중
   *
   * 결제 요청은 보냈으나 결과를 받지 못한 상태입니다. 잠시 뒤 완료나 실패로 정리됩니다.
   */
  @Serializable(PendingSerializer::class)
  public data object Pending : SubscriptionInvoiceStatus {
    override val value: String = "PENDING"
  }
  public object PendingSerializer : KSerializer<Pending> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Pending::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Pending = decoder.decodeString().let {
      if (it != "PENDING") {
        throw SerializationException("Expected PENDING")
      } else {
        return Pending
      }
    }
    override fun serialize(encoder: Encoder, value: Pending): Unit = encoder.encodeString(value.value)
  }
  /** 결제 완료 */
  @Serializable(PaidSerializer::class)
  public data object Paid : SubscriptionInvoiceStatus {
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
  /** 결제 실패 */
  @Serializable(FailedSerializer::class)
  public data object Failed : SubscriptionInvoiceStatus {
    override val value: String = "FAILED"
  }
  public object FailedSerializer : KSerializer<Failed> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Failed::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Failed = decoder.decodeString().let {
      if (it != "FAILED") {
        throw SerializationException("Expected FAILED")
      } else {
        return Failed
      }
    }
    override fun serialize(encoder: Encoder, value: Failed): Unit = encoder.encodeString(value.value)
  }
  /** 취소됨 */
  @Serializable(CanceledSerializer::class)
  public data object Canceled : SubscriptionInvoiceStatus {
    override val value: String = "CANCELED"
  }
  public object CanceledSerializer : KSerializer<Canceled> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Canceled::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Canceled = decoder.decodeString().let {
      if (it != "CANCELED") {
        throw SerializationException("Expected CANCELED")
      } else {
        return Canceled
      }
    }
    override fun serialize(encoder: Encoder, value: Canceled): Unit = encoder.encodeString(value.value)
  }
  /** 수동 완납 처리됨 */
  @Serializable(PaidManuallySerializer::class)
  public data object PaidManually : SubscriptionInvoiceStatus {
    override val value: String = "PAID_MANUALLY"
  }
  public object PaidManuallySerializer : KSerializer<PaidManually> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(PaidManually::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): PaidManually = decoder.decodeString().let {
      if (it != "PAID_MANUALLY") {
        throw SerializationException("Expected PAID_MANUALLY")
      } else {
        return PaidManually
      }
    }
    override fun serialize(encoder: Encoder, value: PaidManually): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceStatus
}


public object SubscriptionInvoiceStatusSerializer : KSerializer<SubscriptionInvoiceStatus> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceStatus::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceStatus {
    val value = decoder.decodeString()
    return when (value) {
      "PENDING" -> SubscriptionInvoiceStatus.Pending
      "PAID" -> SubscriptionInvoiceStatus.Paid
      "FAILED" -> SubscriptionInvoiceStatus.Failed
      "CANCELED" -> SubscriptionInvoiceStatus.Canceled
      "PAID_MANUALLY" -> SubscriptionInvoiceStatus.PaidManually
      else -> SubscriptionInvoiceStatus.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceStatus): Unit = encoder.encodeString(value.value)
}
