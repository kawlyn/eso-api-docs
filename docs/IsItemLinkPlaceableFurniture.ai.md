+++
title = "IsItemLinkPlaceableFurniture"
api_version = "101051"
category = "General"
+++

# IsItemLinkPlaceableFurniture

Checks if the specified item link represents placeable furniture.

## Signature

```lua
IsItemLinkPlaceableFurniture(string itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPlaceableFurniture | bool | True if the item is placeable furniture, false otherwise. |

## Example

```lua
local isFurniture = IsItemLinkPlaceableFurniture(itemLink)
