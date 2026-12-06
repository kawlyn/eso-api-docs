+++
title = "GetItemLinkSellInformation"
api_version = "101051"
category = "General"
+++

# GetItemLinkSellInformation

Returns sell information for an item link, such as price and quantity.

## Signature

```lua
GetItemLinkSellInformation(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sellInformation | ItemSellInformation | Information regarding the sell price and quantity of the item. |

## Example

```lua
local itemLink = GetStoreItemLink(entryIndex)
local sellInformation = GetItemLinkSellInformation(itemLink)
