+++
title = "AcceptGuildApplication"
api_version = "101051"
category = "Guilds"
+++

# AcceptGuildApplication

Processes a guild application request for a specific guild and index, returning a result indicating success or failure.

## Signature

```lua
AcceptGuildApplication(*integer* _guildId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to which the application belongs. |
| index | luaindex | The index of the application to accept. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| acceptedResult | [GuildProcessApplicationResponse](#GuildProcessApplicationResponse) | A response indicating the result of the application process. |

## Example

```lua
local dialogData = {
    guildId = 12345,
    index = 1
}
local acceptApplicationResult = AcceptGuildApplication(dialogData.guildId, dialogData.index)
if ZO_GuildFinder_Manager.IsFailedApplicationResult(acceptApplicationResult) then
    ZO_Dialogs_ShowPlatformDialog("GUILD_FINDER_PROCESS_APPLICATION_FAILED", nil, { mainTextParams = { acceptApplicationResult } })
end
