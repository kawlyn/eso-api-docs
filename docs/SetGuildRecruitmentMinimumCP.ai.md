+++
title = "SetGuildRecruitmentMinimumCP"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentMinimumCP

Sets the minimum Crafted Points requirement for a guild's recruitment listing.

## Signature

```lua
SetGuildRecruitmentMinimumCP(*integer* _guildId_, *integer* _minimumCP_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| minimumCP | integer | The minimum Crafted Points value. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local maxAllowedValue = 1000
SetGuildRecruitmentMinimumCP(guildId, maxAllowedValue)
