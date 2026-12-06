+++
title = "GetItemLinkIcon"
api_version = "101051"
category = "General"
+++

# GetItemLinkIcon

Returns the icon texture name for the specified item link.

## Signature

```lua
GetItemLinkIcon(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemIcon | textureName | The icon texture name for the item. |

## Example

```lua
local icon = GetItemLinkIcon(itemLink)
