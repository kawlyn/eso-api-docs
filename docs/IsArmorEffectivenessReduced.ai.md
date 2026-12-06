+++
title = "IsArmorEffectivenessReduced"
api_version = "101051"
category = "General"
+++

# IsArmorEffectivenessReduced

Checks whether the effectiveness of armor in a specific slot is reduced.

## Signature

```lua
IsArmorEffectivenessReduced(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The index of the slot within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| effectivenessReduced | bool | `true` if the armor effectiveness is reduced, otherwise `false`. |

## Example

```lua
local effectivenessReduced = IsArmorEffectivenessReduced(BAG_WORN, 0)
