+++
title = "GetRestyleSlotDyeData"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetRestyleSlotDyeData

Retrieves the dye data for a specific restyle slot based on the given mode, set index, and slot.

## Signature

```lua
GetRestyleSlotDyeData(*[RestyleMode|#RestyleMode]* _restyleMode_, *luaindex* _restyleSetIndex_, *integer* _restyleSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode. |
| restyleSetIndex | luaindex | The dye set index. |
| restyleSlot | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dyeData | integer | The dye data for the slot. |

## Example

```lua
local dyeData = GetRestyleSlotDyeData(RESTYLE_MODE_ARMOR, 1, 0)
