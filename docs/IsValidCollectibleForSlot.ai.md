+++
title = "IsValidCollectibleForSlot"
api_version = "101051"
category = "Collectibles"
+++

# IsValidCollectibleForSlot

Checks if a collectible can be placed in a specific action slot based on the hotbar category.

## Signature

```lua
IsValidCollectibleForSlot(*integer* _collectibleId_, *luaindex* _actionSlotIndex_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The ID of the collectible. |
| actionSlotIndex | luaindex | The index of the action slot. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| valid | bool | True if the collectible is valid for the slot and category, otherwise false. |

## Example

```lua
local validInSlot = IsValidCollectibleForSlot(collectibleId, slotNum, hotbarCategory)
