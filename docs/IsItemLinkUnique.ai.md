+++
title = "IsItemLinkUnique"
api_version = "101051"
category = "General"
+++

# IsItemLinkUnique

Checks if the specified item link represents a unique item.

## Signature

```lua
IsItemLinkUnique(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isUnique | bool | True if the item is unique, false otherwise. |

## Example

```lua
local unique = IsItemLinkUnique(itemLink)
if unique then
    print("Item is unique")
end
