+++
title = "GetTributeCardMechanicInfo"
api_version = "101051"
category = "General"
+++

# GetTributeCardMechanicInfo

Retrieves detailed information about a specific mechanic on a tribute card definition.

## Signature

```lua
GetTributeCardMechanicInfo(*integer* _cardDefId_, *[TributeMechanicActivationSource|#TributeMechanicActivationSource]* _activationSource_, *luaindex* _mechanicIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cardDefId | integer | The definition ID of the tribute card. |
| activationSource | [TributeMechanicActivationSource|#TributeMechanicActivationSource] | The source of the mechanic activation. |
| mechanicIndex | luaindex | The index of the mechanic to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicType | [TributeMechanic|#TributeMechanic] | The type of mechanic. |
| quantity | integer | The quantity associated with the mechanic. |
| comboNum | integer | The combo number. |
| param1 | integer | First parameter. |
| param2 | integer | Second parameter. |
| param3 | integer | Third parameter. |
| triggerId | integer | The ID of the trigger associated with the mechanic. |
| targetPlayer | [TributePlayerPerspective|#TributePlayerPerspective] | The target player perspective. |

## Example

```lua
local cardDefId = 12345
local activationSource = TRIBUTE_MECHANIC_ACTIVATION_SOURCE_TRIGGER
local mechanicIndex = 1

local triggerId = select(7, GetTributeCardMechanicInfo(cardDefId, activationSource, mechanicIndex))
if triggerId ~= 0 then
    -- Handle mechanic
end
