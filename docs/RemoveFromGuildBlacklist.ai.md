+++
title = "RemoveFromGuildBlacklist"
api_version = "101051"
category = "Guilds"
+++

# RemoveFromGuildBlacklist

Removes a player from a guild's blacklist and returns the result status.

## Signature

```lua
RemoveFromGuildBlacklist(*integer* _guildId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| index | luaindex | The index of the blacklist entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [GuildBlacklistResponse|#GuildBlacklistResponse] | The result of the blacklist removal operation. |

## Example

```lua
local blacklistResult = RemoveFromGuildBlacklist(guildId, index)
if not ZO_GuildRecruitment_Manager.IsBlacklistResultSuccessful(blacklistResult) then
    ZO_Dialogs_ShowPlatformDialog("GUILD_FINDER_BLACKLIST_FAILED", nil, { mainTextParams = { blacklistResult } })
end
