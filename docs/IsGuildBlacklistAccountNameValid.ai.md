+++
title = "IsGuildBlacklistAccountNameValid"
api_version = "101051"
category = "Guilds"
+++

# IsGuildBlacklistAccountNameValid

Checks if an account name is valid for a specific guild's blacklist.

## Signature

```lua
IsGuildBlacklistAccountNameValid(integer guildId, string accountName)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| accountName | string | The account name to validate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | [GuildBlacklistResponse] | The result of the validation check. |

## Example

```lua
local result = IsGuildBlacklistAccountNameValid(guildId, accountName)
if not ZO_GuildRecruitment_Manager.IsBlacklistResultSuccessful(result) then
    -- Handle invalid name
end
