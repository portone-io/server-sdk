package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 인보이스 메일 언어 */
@Serializable(SubscriptionInvoiceEmailLocaleSerializer::class)
public sealed interface SubscriptionInvoiceEmailLocale {
  public val value: String
  /** 한국어 */
  @Serializable(KoKrSerializer::class)
  public data object KoKr : SubscriptionInvoiceEmailLocale {
    override val value: String = "KO_KR"
  }
  public object KoKrSerializer : KSerializer<KoKr> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(KoKr::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): KoKr = decoder.decodeString().let {
      if (it != "KO_KR") {
        throw SerializationException("Expected KO_KR")
      } else {
        return KoKr
      }
    }
    override fun serialize(encoder: Encoder, value: KoKr): Unit = encoder.encodeString(value.value)
  }
  /** 영어 */
  @Serializable(EnUsSerializer::class)
  public data object EnUs : SubscriptionInvoiceEmailLocale {
    override val value: String = "EN_US"
  }
  public object EnUsSerializer : KSerializer<EnUs> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(EnUs::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): EnUs = decoder.decodeString().let {
      if (it != "EN_US") {
        throw SerializationException("Expected EN_US")
      } else {
        return EnUs
      }
    }
    override fun serialize(encoder: Encoder, value: EnUs): Unit = encoder.encodeString(value.value)
  }
  /** 일본어 */
  @Serializable(JaJpSerializer::class)
  public data object JaJp : SubscriptionInvoiceEmailLocale {
    override val value: String = "JA_JP"
  }
  public object JaJpSerializer : KSerializer<JaJp> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(JaJp::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): JaJp = decoder.decodeString().let {
      if (it != "JA_JP") {
        throw SerializationException("Expected JA_JP")
      } else {
        return JaJp
      }
    }
    override fun serialize(encoder: Encoder, value: JaJp): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionInvoiceEmailLocale
}


public object SubscriptionInvoiceEmailLocaleSerializer : KSerializer<SubscriptionInvoiceEmailLocale> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionInvoiceEmailLocale::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionInvoiceEmailLocale {
    val value = decoder.decodeString()
    return when (value) {
      "KO_KR" -> SubscriptionInvoiceEmailLocale.KoKr
      "EN_US" -> SubscriptionInvoiceEmailLocale.EnUs
      "JA_JP" -> SubscriptionInvoiceEmailLocale.JaJp
      else -> SubscriptionInvoiceEmailLocale.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionInvoiceEmailLocale): Unit = encoder.encodeString(value.value)
}
