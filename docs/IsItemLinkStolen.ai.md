+++
title = "IsItemLinkStolen"
api_version = "101051"
category = "General"
+++

# IsItemLinkStolen

Checks if the specified item link represents a stolen item.

## Signature

```lua
IsItemLinkStolen(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to check for stolen status. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStolen | bool | True if the item is stolen, false otherwise. |

## Example

```lua
local isStolen = IsItemLinkStolen(itemLink)
