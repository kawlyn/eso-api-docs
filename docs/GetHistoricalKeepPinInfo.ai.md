+++
title = "GetHistoricalKeepPinInfo"
api_version = "101051"
category = "General"
+++

# GetHistoricalKeepPinInfo

Returns the pin type and normalized coordinates for a historical keep on the world map.

## Signature

```lua
GetHistoricalKeepPinInfo(integer keepId, BattlegroundQueryContextType battlegroundContext, number historyPercent)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground. |
| historyPercent | number | The percentage of history to use. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | integer | The type of the map pin. |
| normalizedX | number | The normalized X coordinate. |
| normalizedY | number | The normalized Y coordinate. |

## Example

```lua
local historyPercent = ZO_WorldMap_GetHistoryPercentToUse()
local pinType, locX, locY = GetHistoricalKeepPinInfo(keepId, bgContext, historyPercent)
