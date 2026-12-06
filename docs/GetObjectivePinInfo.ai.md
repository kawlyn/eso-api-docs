+++
title = "GetObjectivePinInfo"
api_version = "101051"
category = "General"
+++

# GetObjectivePinInfo

Returns information about a specific objective pin, including its type, current normalized coordinates, and whether it requires continuous updates.

## Signature

```lua
GetObjectivePinInfo(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep associated with the objective. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | BattlegroundQueryContextType | The context type for battleground queries. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of the objective pin. |
| currentNormalizedX | number | The normalized X coordinate of the pin. |
| currentNormalizedY | number | The normalized Y coordinate of the pin. |
| continuousUpdate | bool | A boolean indicating if the pin requires continuous updates. |

## Example

```lua
local pinType, currentX, currentY, continuousUpdate = GetObjectivePinInfo(keepId, objectiveId, bgContext)
if pinType ~= MAP_PIN_TYPE_INVALID then
    if ZO_WorldMap_IsNormalizedPointInsideMapBounds(currentX, currentY) then
        local objectiveTag = ZO_MapPin.CreateObjectivePinTag(keepId, objectiveId, bgContext)
    end
end
