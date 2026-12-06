+++
title = "IsItemLinkRecipeKnown"
api_version = "101051"
category = "General"
+++

# IsItemLinkRecipeKnown

Checks whether the player knows the recipe contained within the specified item link.

## Signature

```lua
IsItemLinkRecipeKnown(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check for recipe knowledge. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRecipeKnown | bool | True if the player knows the recipe, false otherwise. |

## Example

```lua
if IsItemLinkRecipeKnown(itemLink) then
    -- Handle known recipe
else
    -- Handle unknown recipe
end
