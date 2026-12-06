+++
title = "IsItemVisuallyDisabledInVengeance"
api_version = "101051"
category = "General"
+++

# IsItemVisuallyDisabledInVengeance

Checks if an item is visually disabled in the Vengeance ruleset.

## Signature

```lua
IsItemVisuallyDisabledInVengeance(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isDisabled | bool | True if the item is visually disabled in Vengeance, false otherwise. |

## Example

```lua
local isUsable = not IsItemVisuallyDisabledInVengeance(itemData.bagId, itemData.slotIndex)
