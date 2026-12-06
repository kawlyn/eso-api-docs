+++
title = "GetLootItemLink"
api_version = "101051"
category = "General"
+++

# GetLootItemLink

Retrieves the item link for a specific loot entry based on the provided loot ID and link style.

## Signature

```lua
GetLootItemLink(*integer* _lootId_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lootId | integer | The unique identifier of the loot entry. |
| linkStyle | [LinkStyle|#LinkStyle] | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string. |

## Example

```lua
local lootLink = GetLootItemLink(lootId, linkStyle)
