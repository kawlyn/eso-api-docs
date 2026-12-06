+++
title = "GetItemLinkRefinedMaterialItemLink"
api_version = "101051"
category = "General"
+++

# GetItemLinkRefinedMaterialItemLink

Returns the item link of the refined material from a base material item link.

## Signature

```lua
GetItemLinkRefinedMaterialItemLink(*string* _itemLink_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to parse. |
| linkStyle | [LinkStyle|#LinkStyle] | The style to apply to the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| refinedItemLink | string | The item link of the refined material. |

## Example

```lua
local refinedItemLink = GetItemLinkRefinedMaterialItemLink(itemLink)
if(refinedItemLink ~= "") then
    local refinedItemName = GetItemLinkName(refinedItemLink)
end
