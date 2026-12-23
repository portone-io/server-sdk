package io.portone.sdk.server.subscription

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/**
 * 구독의 마지막 인보이스 상태 조건
 *
 * 마지막 인보이스는 구독 등록을 기다리는 인보이스를 뺀 인보이스 중 청구 일시가 가장 늦은 것입니다. 기간 제한 없이 모든 인보이스에서 고릅니다.
 */
@Serializable(SubscriptionLatestInvoiceStatusFilterSerializer::class)
public sealed interface SubscriptionLatestInvoiceStatusFilter {
  public val value: String
  /** 결제 결과 대기 중 */
  @Serializable(PendingSerializer::class)
  public data object Pending : SubscriptionLatestInvoiceStatusFilter {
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
  public data object Paid : SubscriptionLatestInvoiceStatusFilter {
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
  public data object Failed : SubscriptionLatestInvoiceStatusFilter {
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
  public data object Canceled : SubscriptionLatestInvoiceStatusFilter {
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
  public data object PaidManually : SubscriptionLatestInvoiceStatusFilter {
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
  /**
   * 인보이스 없음
   *
   * 마지막 인보이스가 없는 구독입니다.
   */
  @Serializable(NoneSerializer::class)
  public data object None : SubscriptionLatestInvoiceStatusFilter {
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
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionLatestInvoiceStatusFilter
}


public object SubscriptionLatestInvoiceStatusFilterSerializer : KSerializer<SubscriptionLatestInvoiceStatusFilter> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionLatestInvoiceStatusFilter::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionLatestInvoiceStatusFilter {
    val value = decoder.decodeString()
    return when (value) {
      "PENDING" -> SubscriptionLatestInvoiceStatusFilter.Pending
      "PAID" -> SubscriptionLatestInvoiceStatusFilter.Paid
      "FAILED" -> SubscriptionLatestInvoiceStatusFilter.Failed
      "CANCELED" -> SubscriptionLatestInvoiceStatusFilter.Canceled
      "PAID_MANUALLY" -> SubscriptionLatestInvoiceStatusFilter.PaidManually
      "NONE" -> SubscriptionLatestInvoiceStatusFilter.None
      else -> SubscriptionLatestInvoiceStatusFilter.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionLatestInvoiceStatusFilter): Unit = encoder.encodeString(value.value)
}
