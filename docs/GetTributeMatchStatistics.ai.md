+++
title = "GetTributeMatchStatistics"
api_version = "101051"
category = "General"
+++

# GetTributeMatchStatistics

Retrieves statistics for the current Tribute match, including duration, gold earned, and cards acquired.

## Signature

```lua
GetTributeMatchStatistics()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| matchDurationMS | integer | The duration of the match in milliseconds. |
| goldAccumulated | integer | The total gold accumulated during the match. |
| cardsAcquired | integer | The number of cards acquired during the match. |

## Example

```lua
local matchDurationMS, goldAccumulated, cardsAcquired = GetTributeMatchStatistics()
self.statisticsDuration:SetText(ZO_FormatTimeMilliseconds(matchDurationMS, DESCRIPTIVE_MINIMAL_HIDE_ZEROES))
self.statisticsGold:SetText(goldAccumulated)
