+++
title = "IsRestyleSlotTypeDyeable"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsRestyleSlotTypeDyeable

Checks whether a specific restyle slot type is dyeable for a given restyle mode.

## Signature

```lua
IsRestyleSlotTypeDyeable(*[RestyleMode|#RestyleMode]* _restyleMode_, *integer* _restyleSlotType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | RestyleMode | The restyle mode to check against. |
| restyleSlotType | integer | The slot type to check for dyeability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDyeable | bool | True if the slot type is dyeable, false otherwise. |

## Example

```lua
local isDyeable = IsRestyleSlotTypeDyeable(RESTYLE_GAMEPAD:GetMode(), data.restyleIndex)
