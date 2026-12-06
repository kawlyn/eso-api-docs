+++
title = "GetObjectiveReturnPinInfo"
api_version = "101051"
category = "General"
+++

# GetObjectiveReturnPinInfo

Retrieves information about the return pin for a specific objective on a map, including its type, normalized coordinates, and update flag.

## Signature

```lua
GetObjectiveReturnPinInfo(integer keepId, integer objectiveId, BattlegroundQueryContextType battlegroundContext)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | BattlegroundQueryContextType | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The type of the return pin. |
| returnNormalizedX | number | The normalized X coordinate of the return pin. |
| returnNormalizedY | number | The normalized Y coordinate of the return pin. |
| continuousUpdate | bool | A flag indicating if the pin requires continuous updates. |

## Example

```lua
local returnPinType, returnX, returnY, returnContinuousUpdate = GetObjectiveReturnPinInfo(keepId, objectiveId, bgContext)
if returnPinType ~= MAP_PIN_TYPE_INVALID then
    local returnTag = ZO_MapPin.CreateObjectivePinTag(keepId, objectiveId, bgContext)
    local returnPin = self:CreatePin(returnPinType, returnTag, returnX, returnY)
end
