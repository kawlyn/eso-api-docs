+++
title = "GetItemLinkFilterTypeInfo"
api_version = "101051"
category = "General"
+++

# GetItemLinkFilterTypeInfo

Returns the filter type associated with the provided item link.

## Signature

```lua
GetItemLinkFilterTypeInfo(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemFilterType | [ItemFilterType|#ItemFilterType] | The filter type of the item link. |

## Example

```lua
local itemLink = "some_item_link_string"
local filterData = { GetItemLinkFilterTypeInfo(itemLink) }
local filterType = filterData.itemFilterType
