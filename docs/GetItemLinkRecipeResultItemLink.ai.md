+++
title = "GetItemLinkRecipeResultItemLink"
api_version = "101051"
category = "General"
+++

# GetItemLinkRecipeResultItemLink

Retrieves the item link of the item created by a recipe from the provided item link.

## Signature

```lua
* GetItemLinkRecipeResultItemLink(*string* _itemLink_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link of the recipe result, or an empty string if the item is not a recipe result. |

## Example

```lua
local itemLink = "someItemLink"
local resultItemLink = GetItemLinkRecipeResultItemLink(itemLink)
if resultItemLink ~= "" then
    -- Handle recipe result
end
