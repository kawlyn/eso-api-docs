+++
title = "GetHouseToursRecommendationsTimeRemainingS"
api_version = "101051"
category = "General"
+++

# GetHouseToursRecommendationsTimeRemainingS

Returns the time remaining in seconds until house tour recommendations reset.

## Signature

```lua
GetHouseToursRecommendationsTimeRemainingS()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingS | integer | The time remaining in seconds until house tour recommendations reset. |

## Example

```lua
local recommendationsResetTimeRemainingMS = GetHouseToursRecommendationsTimeRemainingS()
local recommendationsResetTimeRemainingString = ZO_FormatTimeLongDurationExpiration(recommendationsResetTimeRemainingMS)
