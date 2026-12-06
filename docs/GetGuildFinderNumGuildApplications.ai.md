+++
title = "GetGuildFinderNumGuildApplications"
api_version = "101051"
category = "Guilds"
+++

# GetGuildFinderNumGuildApplications

Returns the number of pending applications for a specific guild in the Guild Finder.

## Signature

```lua
GetGuildFinderNumGuildApplications(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numApplications | integer | The number of pending applications for the specified guild. |

## Example

```lua
if GetGuildFinderNumGuildApplications(guildId) >= MAX_PENDING_APPLICATIONS_PER_GUILD then
    self.alertControl:SetText(GetString(SI_GUILD_RECRUITMENT_GUILD_LISTING_APPLICATIONS_FULL_GUILD_ALERT))
    hideAlert = false
end
