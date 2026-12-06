+++
title = "GetPlayerApplicationNotificationInfo"
api_version = "101051"
category = "General"
+++

# GetPlayerApplicationNotificationInfo

Retrieves information about a specific player application notification, including the guild name, alliance, status, and decline reason.

## Signature

```lua
GetPlayerApplicationNotificationInfo(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the player application notification. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| declineReason | string | The reason for the application decline. |
| guildName | string | The name of the guild. |
| alliance | [Alliance] | The alliance of the guild. |
| applicationStatus | [GuildApplicationStatus] | The status of the application. |

## Example

```lua
local declineText, guildName, guildAlliance, reason = GetPlayerApplicationNotificationInfo(index)
