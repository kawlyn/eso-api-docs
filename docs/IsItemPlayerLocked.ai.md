+++
title = "IsItemPlayerLocked"
api_version = "101051"
category = "General"
+++

# IsItemPlayerLocked

Checks whether the item in the specified bag and slot is locked by the player.

## Signature

```lua
IsItemPlayerLocked(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| playerLocked | bool | True if the item is locked, false otherwise. |

## Example

```lua
local bagId = BAG_BACKPACK
local slotIndex = 1
if IsItemPlayerLocked(bagId, slotIndex) then
    print("Item is locked")
else
    print("Item is unlocked")
end
