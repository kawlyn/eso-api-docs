+++
title = "GetItemLinkFlavorText"
api_version = "101051"
category = "General"
+++

# GetItemLinkFlavorText

Retrieves the flavor text associated with an item link.

## Signature

```lua
function GetItemLinkFlavorText(itemLink)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| flavorText | string | The flavor text of the item. |

## Example

```lua
local flavorText = GetItemLinkFlavorText(itemLink)
if flavorText ~= "" then
    self:AddSubLabel(flavorText)
end
