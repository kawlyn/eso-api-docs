+++
title = "GetItemBoPTradeableDisplayNamesString"
api_version = "101051"
category = "General"
+++

# GetItemBoPTradeableDisplayNamesString

Returns a string containing the display names of items that are Bound on Pickup and tradeable.

## Signature

```lua
*GetItemBoPTradeableDisplayNamesString(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| namesString | string | The string containing the display names. |

## Example

```lua
local tradeBoPData = {}
if IsItemBoPAndTradeable(bagId, slotIndex) then
    tradeBoPData = {
        timeRemaining = GetItemBoPTimeRemainingSeconds(bagId, slotIndex),
        namesString = GetItemBoPTradeableDisplayNamesString(bagId, slotIndex),
    }
end
