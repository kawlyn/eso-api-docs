+++
title = "DoesGuildHaveActivityAttribute"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildHaveActivityAttribute

Checks whether a specific guild has a specific activity attribute enabled.

## Signature

```lua
DoesGuildHaveActivityAttribute(*integer* _guildId_, *[GuildActivityAttributeValue|#GuildActivityAttributeValue]* _activity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |
| activity | [GuildActivityAttributeValue|#GuildActivityAttributeValue] | The activity attribute to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasActivity | bool | True if the guild has the activity attribute, false otherwise. |

## Example

No examples found in call sites.
