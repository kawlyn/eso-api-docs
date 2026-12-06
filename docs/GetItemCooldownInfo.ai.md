+++
title = "GetItemCooldownInfo"
api_version = "101051"
category = "General"
+++

# GetItemCooldownInfo

Retrieves the remaining time and total duration of the cooldown for an item in a specific bag and slot.

## Signature

```lua
GetItemCooldownInfo(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| remain | integer | The remaining time in milliseconds. |
| duration | integer | The total cooldown duration in milliseconds. |

## Example

```lua
local remaining, duration = GetItemCooldownInfo(bagId, slotIndex)
