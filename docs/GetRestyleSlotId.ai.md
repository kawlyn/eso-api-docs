+++
title = "GetRestyleSlotId"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetRestyleSlotId

Returns the unique identifier for a specific restyle slot based on the provided mode, set index, and slot type.

## Signature

```lua
GetRestyleSlotId([RestyleMode|#RestyleMode] restyleMode, luaindex restyleSetIndex, integer restyleSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | None |
| restyleSetIndex | luaindex | None |
| restyleSlot | integer | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| id | integer | None |

## Example

```lua
local id = GetRestyleSlotId(RESTYLE_MODE_ARMOR, 1, 0)
