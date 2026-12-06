+++
title = "HasGuildRecruitmentDataChanged"
api_version = "101051"
category = "Guilds"
+++

# HasGuildRecruitmentDataChanged

Checks if the recruitment data for a specific guild has changed since the last save.

## Signature

```lua
HasGuildRecruitmentDataChanged(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| dataChanged | bool | True if the recruitment data has changed, false otherwise. |

## Example

```lua
if HasGuildRecruitmentDataChanged(guildId) then
    -- Data has changed
end
