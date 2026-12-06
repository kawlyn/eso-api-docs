+++
title = "IsPlayerInsidePinArea"
api_version = "101051"
category = "General"
+++

# IsPlayerInsidePinArea

Checks whether the player is currently inside a specific area defined by a map pin type and three integer parameters.

## Signature

```lua
IsPlayerInsidePinArea(*[MapDisplayPinType|#MapDisplayPinType]* _pinType_, *integer* _param1_, *integer* _param2_, *integer* _param3_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| pinType | MapDisplayPinType | The map pin type to check. |
| param1 | integer | The first integer parameter. |
| param2 | integer | The second integer parameter. |
| param3 | integer | The third integer parameter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlayerInside | bool | True if the player is inside the area, false otherwise. |

## Example

```lua
local journalIndex = 1
local stepIndex = 1
local conditionIndex = 1
local pinType = QUEST_AREA_PIN_TYPES[1]
if IsPlayerInsidePinArea(pinType, journalIndex, stepIndex, conditionIndex) then
    print("Player is inside the area.")
end
