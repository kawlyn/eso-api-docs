+++
title = "SetBagItem"
api_version = "101051"
category = "General"
+++

# SetBagItem

Sets the item data for a tooltip based on a specific bag and slot index.

## Signature

```lua
SetBagItem(*[Bag|#Bag]* _bagIndex_, *integer* _slotIndex_, *[ItemTooltipDisplayFlags|#ItemTooltipDisplayFlags]* _displayFlags_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagIndex | Bag | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |
| displayFlags | ItemTooltipDisplayFlags | Flags controlling how the item is displayed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetBagItem(bagId, slotIndex)
