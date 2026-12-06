+++
title = "SetPendingItemPost"
api_version = "101051"
category = "General"
+++

# SetPendingItemPost

Sets the item currently pending for posting to the trading house.

## Signature

```lua
SetPendingItemPost(bag, slot, quantity)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bag | [Bag|#Bag] | The bag containing the item. |
| slot | integer | The slot index of the item. |
| quantity | integer | The quantity of the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if (IsItemStolen(bag, slot)) then
    ZO_Alert(UI_ALERT_CATEGORY_ERROR, SOUNDS.NEGATIVE_CLICK, GetString(SI_STOLEN_ITEM_CANNOT_LIST_MESSAGE))
else
    SetPendingItemPost(bag, slot, stackCount)
    UpdateMouseoverCommand(inventorySlot)
end
