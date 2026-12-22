package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 인보이스 생성 경로 */
@Serializable(SubscriptionInvoiceSourceSerializer::class)
public sealed interface SubscriptionInvoiceSource {
  public val value: String
  /** 청구 주기에 따라 자동 생성 */
  @Serializable(AutoSerializer::class)
  public data object Auto : SubscriptionInvoiceSource {
    override val value: String = "AUTO"
  }
  public object AutoSerializer : KSerializer<Auto> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Auto::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Auto = decoder.decodeString().let {
      if (it != "AUTO") {
        throw SerializationException("Expected AUTO")
      } else {
        return Auto
      }
    }
    override fun serialize(encoder: Encoder, value: Auto): Unit = encoder.encodeString(value.value)
  }
  /** 수동 청구로 생성 */
  @Serializable(ManualSerializer::class)
  public data object Manual : SubscriptionInvoiceSource {
    override val value: String = "MANUAL"
  }
  public object ManualSerializer : KSerializer<Manual> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Manual::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Manual = decoder.decodeString().let {
      if (it != "MANUAL") {
        throw SerializationException("Expected MANUAL")
      } else {
        return Manual
      }
    }
    override fun serialize(encoder: Encoder, value: Manual): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceSource
}


public object SubscriptionInvoiceSourceSerializer : KSerializer<SubscriptionInvoiceSource> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceSource::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceSource {
    val value = decoder.decodeString()
    return when (value) {
      "AUTO" -> SubscriptionInvoiceSource.Auto
      "MANUAL" -> SubscriptionInvoiceSource.Manual
      else -> SubscriptionInvoiceSource.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceSource): Unit = encoder.encodeString(value.value)
}
