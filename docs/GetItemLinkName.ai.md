+++
title = "GetItemLinkName"
api_version = "101051"
category = "General"
+++

# GetItemLinkName

Returns the name of the item represented by the provided item link.

## Signature

```lua
GetItemLinkName(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to get the name from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemName | string | The name of the item. |

## Example

```lua
local itemLink = "itemLinkString"
local itemName = GetItemLinkName(itemLink)
