+++
title = "SetGuildRecruitmentSecondaryFocus"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentSecondaryFocus

Sets the secondary focus attribute for a guild recruitment listing.

## Signature

```lua
SetGuildRecruitmentSecondaryFocus(*integer* _guildId_, *[GuildFocusAttributeValue|#GuildFocusAttributeValue]* _secondaryFocus_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| secondaryFocus | [GuildFocusAttributeValue|#GuildFocusAttributeValue] | The secondary focus attribute value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
updateFunction = function(...)
    SetGuildRecruitmentSecondaryFocus(...)
end
