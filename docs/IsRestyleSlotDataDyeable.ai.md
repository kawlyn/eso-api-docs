+++
title = "IsRestyleSlotDataDyeable"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# IsRestyleSlotDataDyeable

Checks if a specific restyle slot is dyeable based on the provided mode, set index, and slot.

## Signature

```lua
IsRestyleSlotDataDyeable([RestyleMode|#RestyleMode] restyleMode, luaindex restyleSetIndex, integer restyleSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode to check. |
| restyleSetIndex | luaindex | The index of the restyle set. |
| restyleSlot | integer | The slot to check for dyeability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDyeable | bool | True if the slot is dyeable, false otherwise. |

## Example

```lua
local dyeable = IsRestyleSlotDataDyeable(RESTYLE_MODE_ARMOR, 1, 0)
