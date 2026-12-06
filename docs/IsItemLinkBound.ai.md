+++
title = "IsItemLinkBound"
api_version = "101051"
category = "General"
+++

# IsItemLinkBound

Checks whether the specified item link is bound to the player.

## Signature

```lua
IsItemLinkBound(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link string to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isBound | bool | True if the item is bound, false otherwise. |

## Example

```lua
local itemLink = "itemLinkString"
local isBound = IsItemLinkBound(itemLink)
if isBound then
    print("Item is bound")
end
