+++
title = "SetGuildBlacklistNote"
api_version = "101051"
category = "Guilds"
+++

# SetGuildBlacklistNote

Updates the note for a specific entry in the guild blacklist.

## Signature

```lua
SetGuildBlacklistNote(integer guildId, luaindex index, string note)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| index | luaindex | The index of the blacklist entry. |
| note | string | The new note text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | GuildBlacklistResponse | The result of the blacklist note update operation. |

## Example

```lua
local blacklistResult = SetGuildBlacklistNote(12345, 1, "Do not invite")
if not ZO_GuildRecruitment_Manager.IsBlacklistResultSuccessful(blacklistResult) then
    ZO_Dialogs_ShowPlatformDialog("GUILD_FINDER_BLACKLIST_FAILED", nil, { mainTextParams = { blacklistResult } })
end
