+++
title = "DoesHistoryRequireMapRebuild"
api_version = "101051"
category = "General"
+++

# DoesHistoryRequireMapRebuild

Determines whether the map history needs to be rebuilt based on the change in history percentage and the battleground query context type.

## Signature

```lua
DoesHistoryRequireMapRebuild([BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext, number oldHistoryPercent, number newHistoryPercent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |
| oldHistoryPercent | number | The previous history percentage value. |
| newHistoryPercent | number | The new history percentage value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| needsRebuild | bool | True if the map history requires rebuilding, false otherwise. |

## Example

```lua
local oldValue = 50
local g_historyPercent = 75
if DoesHistoryRequireMapRebuild(ZO_WorldMap_GetBattlegroundQueryType(), oldValue, g_historyPercent) then
    RebuildMapHistory()
end
