+++
title = "GetInventoryItemPreviewActionDisplayName"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetInventoryItemPreviewActionDisplayName

Returns the display name of a specific action associated with an inventory item preview.

## Signature

```lua
GetInventoryItemPreviewActionDisplayName(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex* _variation_, *luaindex* _action_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag identifier. |
| slotIndex | integer | Slot index. |
| variation | luaindex | Item variation index. |
| action | luaindex | Action index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| actionDisplayName | string | The display name of the action. |

## Example

```lua
local bagId = BAG_BACKPACK
local slotIndex = 1
local variation = 0
local action = 1
local actionDisplayName = GetInventoryItemPreviewActionDisplayName(bagId, slotIndex, variation, action)
