+++
title = "SetItemIsPlayerLocked"
api_version = "101051"
category = "General"
+++

# SetItemIsPlayerLocked

Sets whether the item in the specified inventory slot is locked by the player.

## Signature

```lua
SetItemIsPlayerLocked(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *bool* _playerLocked_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag identifier. |
| slotIndex | integer | Slot index within the bag. |
| playerLocked | bool | True to lock the item, false to unlock it. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local function MarkAsPlayerLockedHelper(bag, index, isPlayerLocked)
    SetItemIsPlayerLocked(bag, index, isPlayerLocked)
    PlaySound(isPlayerLocked and SOUNDS.INVENTORY_ITEM_LOCKED or SOUNDS.INVENTORY_ITEM_UNLOCKED)
end
