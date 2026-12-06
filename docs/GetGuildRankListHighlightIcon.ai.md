+++
title = "GetGuildRankListHighlightIcon"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankListHighlightIcon

Returns the texture name for the highlight icon associated with the specified rank icon index.

## Signature

```lua
GetGuildRankListHighlightIcon(luaindex iconIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| iconIndex | luaindex | The rank icon index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name for the highlight icon. |

## Example

```lua
local iconIndex = 1
GetControl("MyControl", "IconHighlight"):SetTexture(GetGuildRankListHighlightIcon(iconIndex))
