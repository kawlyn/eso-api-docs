+++
title = "IsCurrentBattlegroundStateTimed"
api_version = "101051"
category = "General"
+++

# IsCurrentBattlegroundStateTimed

Checks if the current battleground state has a time limit.

## Signature

```lua
IsCurrentBattlegroundStateTimed()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isTimed | bool | True if the current battleground state has a time limit, otherwise false. |

## Example

```lua
if IsCurrentBattlegroundStateTimed() then
    local currentBattlegroundTimeMS = GetCurrentBattlegroundStateTimeRemaining()
    local formattedTime = ZO_FormatTime(zo_ceil(currentBattlegroundTimeMS / 1000), TIME_FORMAT_STYLE_DESCRIPTIVE, TIME_FORMAT_PRECISION_SECONDS, TIME_FORMAT_DIRECTION_DESCENDING)
end
