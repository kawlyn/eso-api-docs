+++
title = "GetGuildKioskAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildKioskAttribute

Retrieves the name of the kiosk owned by the specified guild.

## Signature

```lua
GetGuildKioskAttribute(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| ownedKioskName | string:nilable | The name of the kiosk owned by the guild, or nil if none. |

## Example

```lua
local kioskName = GetGuildKioskAttribute(guildId)
