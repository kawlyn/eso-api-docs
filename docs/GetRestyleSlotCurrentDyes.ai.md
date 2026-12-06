+++
title = "GetRestyleSlotCurrentDyes"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetRestyleSlotCurrentDyes

Returns the primary, secondary, and accent dye IDs for a specific restyle slot.

## Signature

```lua
GetRestyleSlotCurrentDyes(*[RestyleMode|#RestyleMode]* _restyleMode_, *luaindex* _restyleSetIndex_, *integer* _restyleSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode. |
| restyleSetIndex | luaindex | The restyle set index. |
| restyleSlot | integer | The restyle slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryDyeId | integer | The ID of the primary dye. |
| secondaryDyeId | integer | The ID of the secondary dye. |
| accentDyeId | integer | The ID of the accent dye. |

## Example

```lua
local primaryDyeId, secondaryDyeId, accentDyeId = GetRestyleSlotCurrentDyes(RESTYLE_MODE_ARMOR, 1, 0)
