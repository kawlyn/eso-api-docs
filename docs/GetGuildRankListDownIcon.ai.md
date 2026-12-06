+++
title = "GetGuildRankListDownIcon"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankListDownIcon

Returns the texture name for the down arrow icon of a guild rank based on the provided index.

## Signature

```lua
GetGuildRankListDownIcon(*luaindex* _iconIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| iconIndex | luaindex | Index used to look up the specific down arrow icon texture. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | Texture name to be set on a control. |

## Example

```lua
local iconIndex = 1
local texture = GetGuildRankListDownIcon(iconIndex)
GetControl("MyControl", "Icon"):SetTexture(texture)
