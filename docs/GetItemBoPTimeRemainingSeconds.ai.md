+++
title = "GetItemBoPTimeRemainingSeconds"
api_version = "101051"
category = "General"
+++

# GetItemBoPTimeRemainingSeconds

Returns the time remaining in seconds for a Bound on Pickup item.

## Signature

```lua
*GetItemBoPTimeRemainingSeconds(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag identifier |
| slotIndex | integer | Slot index |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingS | integer | Time remaining in seconds |

## Example

```lua
local timeRemaining = GetItemBoPTimeRemainingSeconds(bagId, slotIndex)
