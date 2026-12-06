+++
title = "GetItemSellInformation"
api_version = "101051"
category = "General"
+++

# GetItemSellInformation

Retrieves sell information for an item in a specific bag and slot.

## Signature

```lua
GetItemSellInformation(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag](#Bag) | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sellInformation | [ItemSellInformation](#ItemSellInformation) | The item sell information. |

## Example

```lua
local newItemSellInformation = GetItemSellInformation(bagId, slotIndex)
