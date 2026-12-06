+++
title = "SetPendingSlotDyes"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# SetPendingSlotDyes

Sets the pending dyes for a specific slot type, set, and restyle mode.

## Signature

```lua
SetPendingSlotDyes(*[RestyleMode|#RestyleMode]* _restyleMode_, *luaindex* _restyleSetIndex_, *integer* _restyleSlotType_, *integer* _primaryDyeId_, *integer* _secondaryDyeId_, *integer* _accentDyeId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode (e.g., equipment). |
| restyleSetIndex | luaindex | The index of the dye set. |
| restyleSlotType | integer | The type of the slot. |
| primaryDyeId | integer | The ID of the primary dye. |
| secondaryDyeId | integer | The ID of the secondary dye. |
| accentDyeId | integer | The ID of the accent dye. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetPendingSlotDyes(RESTYLE_MODE_EQUIPMENT, ZO_RESTYLE_DEFAULT_SET_INDEX, EQUIP_SLOT_BODY, 12345, 67890, 11111)
