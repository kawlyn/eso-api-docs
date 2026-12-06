+++
title = "DoesGuildDataHaveInitializedAttributes"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildDataHaveInitializedAttributes

Checks if specific guild metadata attributes have been initialized for a given guild ID.

## Signature

```lua
DoesGuildDataHaveInitializedAttributes(*integer* _guildId_, *[GuildMetaDataAttribute|#GuildMetaDataAttribute]* _attribute_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |
| attribute | [GuildMetaDataAttribute|#GuildMetaDataAttribute] | The specific attribute to check for initialization. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAllData | bool | True if the attribute has been initialized, false otherwise. |

## Example

```lua
local hasGuildData = DoesGuildDataHaveInitializedAttributes(guildId, attribute)
