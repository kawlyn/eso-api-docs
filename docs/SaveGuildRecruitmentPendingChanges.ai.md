+++
title = "SaveGuildRecruitmentPendingChanges"
api_version = "101051"
category = "Guilds"
+++

# SaveGuildRecruitmentPendingChanges

Saves pending recruitment changes for a specific guild and returns a list of required fields that are still missing.

## Signature

```lua
SaveGuildRecruitmentPendingChanges(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild whose recruitment changes are being saved. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| neededRequiredFields | [GuildMetaDataAttribute] | A table containing the `GuildMetaDataAttribute` values for the required fields that are still missing. |

## Example

```lua
local remainingRequiredFields = { SaveGuildRecruitmentPendingChanges(guildId) }
if #remainingRequiredFields > 0 then
    -- Handle missing required fields
end
