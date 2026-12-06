+++
title = "GetTradingHouseSearchResultItemLink"
api_version = "101051"
category = "General"
+++

# GetTradingHouseSearchResultItemLink

Returns the item link string for a specific trading house search result based on the provided index and link style.

## Signature

```lua
GetTradingHouseSearchResultItemLink(*luaindex* _index_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the trading house search result. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to return. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string for the search result. |

## Example

```lua
local itemLink = GetTradingHouseSearchResultItemLink(1, LINK_STYLE_SHORT)
