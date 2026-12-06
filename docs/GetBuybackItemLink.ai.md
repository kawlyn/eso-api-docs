+++
title = "GetBuybackItemLink"
api_version = "101051"
category = "General"
+++

# GetBuybackItemLink

Returns the item link for the specified buyback item entry.

## Signature

```lua
GetBuybackItemLink(*luaindex* _entryIndex_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| entryIndex | luaindex | Index of the buyback item entry. |
| linkStyle | [LinkStyle|#LinkStyle] | Optional style for the link. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local itemLink = GetBuybackItemLink(itemIndex)
