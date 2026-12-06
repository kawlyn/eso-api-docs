+++
title = "GetItemLinkTooltipRequiresCollectibleId"
api_version = "101051"
category = "Collectibles"
+++

# GetItemLinkTooltipRequiresCollectibleId

Returns the collectible ID associated with the provided item link.

## Signature

```lua
GetItemLinkTooltipRequiresCollectibleId(*string* _itemLink_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| collectibleId | integer | The collectible ID associated with the item link, or 0 if none. |

## Example

```lua
local collectibleId = GetItemLinkTooltipRequiresCollectibleId(itemLink)
if collectibleId ~= 0 then
    local text = self:GetRequiredCollectibleText(collectibleId)
    if text ~= "" then
        local section = self:AcquireSection(self:GetStyle("bodySection"))
    end
end
