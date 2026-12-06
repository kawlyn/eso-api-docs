+++
title = "GetForwardCampPinInfo"
api_version = "101051"
category = "General"
+++

# GetForwardCampPinInfo

Retrieves information about a forward camp pin, including its type, normalized coordinates, radius, and usability status.

## Signature

```lua
GetForwardCampPinInfo([BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |
| index | luaindex | The index of the forward camp pin. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | integer | The type of the pin. |
| normalizedX | number | The normalized X coordinate of the pin. |
| normalizedY | number | The normalized Y coordinate of the pin. |
| normalizedRadius | number | The normalized radius of the pin. |
| useable | bool | Whether the forward camp is usable. |

## Example

```lua
local g_queryType = ZO_WorldMap_GetBattlegroundQueryType()
for i = 1, GetNumForwardCamps(g_queryType) do
    local pinType, normalizedX, normalizedY, normalizedRadius, useable = GetForwardCampPinInfo(g_queryType, i)
    if ZO_WorldMap_IsNormalizedPointInsideMapBounds(normalizedX, normalizedY) then
        -- Logic to handle the pin
    end
end
