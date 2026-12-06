+++
title = "GetGuildNameAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildNameAttribute

Retrieves the name of a guild based on the provided guild identifier.

## Signature

```lua
GetGuildNameAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The unique identifier of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildName | string | The name of the specified guild. |

## Example

```lua
local titleText = GetGuildNameAttribute(self.currentGuildId)
