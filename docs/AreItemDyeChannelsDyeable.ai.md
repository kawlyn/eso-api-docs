+++
title = "AreItemDyeChannelsDyeable"
api_version = "101051"
category = "General"
+++

# AreItemDyeChannelsDyeable

Checks which dye channels on an item can be recolored.

## Signature

```lua
AreItemDyeChannelsDyeable(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag\|#Bag] | The bag or bag index containing the item. |
| slotIndex | integer | The slot index of the item within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| primary | bool | True if the primary dye channel can be recolored. |
| secondary | bool | True if the secondary dye channel can be recolored. |
| accent | bool | True if the accent dye channel can be recolored. |

## Example

No examples found in call sites.
