+++
title = "CanItemBePlayerLocked"
api_version = "101051"
category = "General"
+++

# CanItemBePlayerLocked

Checks whether a specific item in a bag can be locked by the player.

## Signature

```lua
CanItemBePlayerLocked(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBePlayerLocked | bool | True if the item can be locked, false otherwise. |

## Example

```lua
local canLock = CanItemBePlayerLocked(bagId, slotIndex)
if canLock then
    -- Logic to lock item
end
