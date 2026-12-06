+++
title = "GetPendingSlotDyes"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetPendingSlotDyes

Retrieves the pending dye IDs for a specific slot based on the provided restyle mode, set index, and slot type.

## Signature

```lua
GetPendingSlotDyes([RestyleMode|#RestyleMode] restyleMode, luaindex restyleSetIndex, integer restyleSlotType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode (e.g., equipment). |
| restyleSetIndex | luaindex | The index of the restyle set. |
| restyleSlotType | integer | The slot type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primaryDyeId | integer | The ID of the primary dye. |
| secondaryDyeId | integer | The ID of the secondary dye. |
| accentDyeId | integer | The ID of the accent dye. |

## Example

```lua
primaryDyeId, secondaryDyeId, accentDyeId = GetPendingSlotDyes(RESTYLE_MODE_EQUIPMENT, ZO_RESTYLE_DEFAULT_SET_INDEX, equipSlot)
