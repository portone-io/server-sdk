package io.portone.sdk.server.common

import kotlinx.serialization.KSerializer
import kotlinx.serialization.Serializable
import kotlinx.serialization.SerializationException
import kotlinx.serialization.descriptors.PrimitiveKind
import kotlinx.serialization.descriptors.PrimitiveSerialDescriptor
import kotlinx.serialization.descriptors.SerialDescriptor
import kotlinx.serialization.encoding.Decoder
import kotlinx.serialization.encoding.Encoder

/** 구독 주기 단위 */
@Serializable(SubscriptionIntervalUnitSerializer::class)
public sealed interface SubscriptionIntervalUnit {
  public val value: String
  /** 일 */
  @Serializable(DaySerializer::class)
  public data object Day : SubscriptionIntervalUnit {
    override val value: String = "DAY"
  }
  public object DaySerializer : KSerializer<Day> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Day::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Day = decoder.decodeString().let {
      if (it != "DAY") {
        throw SerializationException("Expected DAY")
      } else {
        return Day
      }
    }
    override fun serialize(encoder: Encoder, value: Day): Unit = encoder.encodeString(value.value)
  }
  /** 주 */
  @Serializable(WeekSerializer::class)
  public data object Week : SubscriptionIntervalUnit {
    override val value: String = "WEEK"
  }
  public object WeekSerializer : KSerializer<Week> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Week::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Week = decoder.decodeString().let {
      if (it != "WEEK") {
        throw SerializationException("Expected WEEK")
      } else {
        return Week
      }
    }
    override fun serialize(encoder: Encoder, value: Week): Unit = encoder.encodeString(value.value)
  }
  /** 월 */
  @Serializable(MonthSerializer::class)
  public data object Month : SubscriptionIntervalUnit {
    override val value: String = "MONTH"
  }
  public object MonthSerializer : KSerializer<Month> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Month::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Month = decoder.decodeString().let {
      if (it != "MONTH") {
        throw SerializationException("Expected MONTH")
      } else {
        return Month
      }
    }
    override fun serialize(encoder: Encoder, value: Month): Unit = encoder.encodeString(value.value)
  }
  /** 년 */
  @Serializable(YearSerializer::class)
  public data object Year : SubscriptionIntervalUnit {
    override val value: String = "YEAR"
  }
  public object YearSerializer : KSerializer<Year> {
    override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(Year::class.java.name, PrimitiveKind.STRING)
    override fun deserialize(decoder: Decoder): Year = decoder.decodeString().let {
      if (it != "YEAR") {
        throw SerializationException("Expected YEAR")
      } else {
        return Year
      }
    }
    override fun serialize(encoder: Encoder, value: Year): Unit = encoder.encodeString(value.value)
  }
  /** 현재 SDK 버전에서 알 수 없는 응답을 나타냅니다. */
  @ConsistentCopyVisibility
  public data class Unrecognized internal constructor(override val value: String) : SubscriptionIntervalUnit
}


public object SubscriptionIntervalUnitSerializer : KSerializer<SubscriptionIntervalUnit> {
  override val descriptor: SerialDescriptor = PrimitiveSerialDescriptor(SubscriptionIntervalUnit::class.java.name, PrimitiveKind.STRING)
  override fun deserialize(decoder: Decoder): SubscriptionIntervalUnit {
    val value = decoder.decodeString()
    return when (value) {
      "DAY" -> SubscriptionIntervalUnit.Day
      "WEEK" -> SubscriptionIntervalUnit.Week
      "MONTH" -> SubscriptionIntervalUnit.Month
      "YEAR" -> SubscriptionIntervalUnit.Year
      else -> SubscriptionIntervalUnit.Unrecognized(value)
    }
  }
  override fun serialize(encoder: Encoder, value: SubscriptionIntervalUnit): Unit = encoder.encodeString(value.value)
}
