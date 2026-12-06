+++
title = "GetTradingHouseListingItemLink"
api_version = "101051"
category = "General"
+++

# GetTradingHouseListingItemLink

Returns the item link for a specific trading house listing index, optionally specifying a link style.

## Signature

```lua
GetTradingHouseListingItemLink(luaindex index, [LinkStyle|#LinkStyle] linkStyle)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house listing. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to return. (Optional) |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string for the listing. |

## Example

```lua
local itemLink = GetTradingHouseListingItemLink(index)
