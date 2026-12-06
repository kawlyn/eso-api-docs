+++
title = "BindItem"
api_version = "101051"
category = "General"
+++

# BindItem

Binds an item in the player's inventory to the player.

## Signature

```lua
BindItem(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag\|#Bag] | The bag containing the item. |
| slotIndex | integer | The slot index of the item in the bag. |

## Returns

| Name | Type | Description |
| :--- | :-- | :--- |
| None |  |  |

## Example

```lua
-- Example usage from inventoryslot.lua
local function TryBindItem(bagId, slotIndex)
    local function OnAcceptCallback()
        BindItem(bagId, slotIndex)
    end
    -- Additional logic follows...
end
