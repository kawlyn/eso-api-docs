+++
title = "GetCurrentBattlegroundStateTimeRemaining"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundStateTimeRemaining

Returns the time remaining in the current battleground state in milliseconds.

## Signature

```lua
GetCurrentBattlegroundStateTimeRemaining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemaining | integer | The time remaining in the current battleground state in milliseconds. |

## Example

```lua
local currentBattlegroundTimeMS = GetCurrentBattlegroundStateTimeRemaining()
local formattedTime = ZO_FormatTime(zo_ceil(currentBattlegroundTimeMS / 1000), TIME_FORMAT_STYLE_DESCRIPTIVE, TIME_FORMAT_PRECISION_SECONDS, TIME_FORMAT_DIRECTION_DESCENDING)
