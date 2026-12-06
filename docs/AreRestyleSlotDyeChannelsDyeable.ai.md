+++
title = "AreRestyleSlotDyeChannelsDyeable"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# AreRestyleSlotDyeChannelsDyeable

Checks whether dye channels for a restyle slot are dyeable.

## Signature

```lua
AreRestyleSlotDyeChannelsDyeable(restyleMode, restyleSetIndex, restyleSlot)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| restyleMode | [RestyleMode|#RestyleMode] | The restyle mode to check. |
| restyleSetIndex | luaindex | The index of the restyle set. |
| restyleSlot | integer | The slot index to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primary | bool | True if the primary dye channel is dyeable. |
| secondary | bool | True if the secondary dye channel is dyeable. |
| accent | bool | True if the accent dye channel is dyeable. |

## Example

```lua
local isPrimaryDyeable, isSecondaryDyeable, isAccentDyeable = AreRestyleSlotDyeChannelsDyeable(RESTYLE_MODE_OUTFIT, 1, 2)
