+++
title = "GetPlacedFurnitureLink"
api_version = "101051"
category = "General"
+++

# GetPlacedFurnitureLink

Returns the item and collectible links for a placed piece of furniture given its ID and link style.

## Signature

```lua
GetPlacedFurnitureLink(id64 placedFurnitureId, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| placedFurnitureId | id64 | The ID of the placed furniture. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemLink | string | The item link for the furniture. |
| collectibleLink | string | The collectible link for the furniture. |

## Example

```lua
local itemLink, collectibleLink = GetPlacedFurnitureLink(1234567890123456789, LINK_STYLE_SHORT)
if itemLink ~= "" then
    print(itemLink)
elseif collectibleLink ~= "" then
    print(collectibleLink)
end
