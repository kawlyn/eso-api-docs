+++
title = "GetTributePatronPassiveMechanicInfo"
api_version = "101051"
category = "General"
+++

# GetTributePatronPassiveMechanicInfo

Retrieves information about a passive mechanic for a specific patron, favor state, and mechanic index.

## Signature

```lua
GetTributePatronPassiveMechanicInfo(*integer* _patronId_, *[TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState]* _favorState_, *luaindex* _mechanicIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state of the patron. |
| mechanicIndex | luaindex | The index of the mechanic. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicType | [TributeMechanic|#TributeMechanic] | The type of the mechanic. |
| quantity | integer | The quantity of the mechanic. |
| param1 | integer | The first parameter of the mechanic. |
| param2 | integer | The second parameter of the mechanic. |
| param3 | integer | The third parameter of the mechanic. |
| triggerId | integer | The ID of the trigger associated with the mechanic. |

## Example

```lua
local patronId = 1
local favorState = TRIBUTE_PATRON_PERSPECTIVE_FAVOR_STATE_FAVOR
local mechanicIndex = 1
local mechanicType, quantity, param1, param2, param3, triggerId = GetTributePatronPassiveMechanicInfo(patronId, favorState, mechanicIndex)
