+++
title = "GetGuildLanguageAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildLanguageAttribute

Returns the language attribute value for a specific guild.

## Signature

```lua
GetGuildLanguageAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| language | [GuildLanguageAttributeValue|#GuildLanguageAttributeValue] | The language attribute value of the guild. |

## Example

```lua
local function GetLanguage(guildData)
    guildData.language = GetGuildLanguageAttribute(guildData.guildId)
end
