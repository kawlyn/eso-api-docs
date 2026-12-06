+++
title = "GetItemLinkTradingHouseItemSearchName"
api_version = "101051"
category = "General"
+++

# GetItemLinkTradingHouseItemSearchName

Retrieves the search text from an item link for the trading house.

## Signature

```lua
GetItemLinkTradingHouseItemSearchName(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to get the search name from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The search text associated with the item link. |

## Example

```lua
local itemLink = "itemLinkString"
local searchText = GetItemLinkTradingHouseItemSearchName(itemLink)
if searchText ~= "" then
    print(searchText)
end
