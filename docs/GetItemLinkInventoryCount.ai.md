+++
title = "GetItemLinkInventoryCount"
api_version = "101051"
category = "General"
+++

# GetItemLinkInventoryCount

Returns the total count of an item in the specified inventory locations based on the provided item link and bag option.

## Signature

```lua
GetItemLinkInventoryCount(string itemLink, InventoryCountBagOption countType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |
| countType | InventoryCountBagOption | The bag option specifying which locations to count. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inventoryCount | integer | The total count of the item in the specified locations. |

## Example

```lua
local stackCount = GetItemLinkInventoryCount(itemLink, INVENTORY_COUNT_BAG_OPTION_BACKPACK)
