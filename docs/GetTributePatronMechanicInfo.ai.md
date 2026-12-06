+++
title = "GetTributePatronMechanicInfo"
api_version = "101051"
category = "General"
+++

# GetTributePatronMechanicInfo

Retrieves information about a specific mechanic for a patron based on the given favor state and mechanic index.

## Signature

```lua
GetTributePatronMechanicInfo(*integer* _patronId_, *[TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState]* _favorState_, *luaindex* _mechanicIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| patronId | integer | The ID of the patron. |
| favorState | [TributePatronPerspectiveFavorState|#TributePatronPerspectiveFavorState] | The favor state to query. |
| mechanicIndex | luaindex | The index of the mechanic to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| mechanicType | [TributeMechanic|#TributeMechanic] | The type of the mechanic. |
| quantity | integer | The quantity associated with the mechanic. |
| param1 | integer | The first parameter of the mechanic. |
| param2 | integer | The second parameter of the mechanic. |
| param3 | integer | The third parameter of the mechanic. |

## Example

```lua
local mechanicType, quantity, param1, param2, param3 = GetTributePatronMechanicInfo(patronId, favorState, mechanicIndex)
