+++
title = "GetGuildRankLargeIcon"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRankLargeIcon

Returns the texture name of the large icon for a guild rank based on the provided icon index.

## Signature

```lua
GetGuildRankLargeIcon(luaindex iconIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| iconIndex | luaindex | The index of the rank icon to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The texture name of the large rank icon. |

## Example

```lua
local rank = self:GetRankById(self.selectedRankId)
local texture = GetGuildRankLargeIcon(rank.iconIndex)
self.rankIconIconControl:SetTexture(texture)
