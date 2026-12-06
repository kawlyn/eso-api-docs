+++
title = "ClearGuildHasNewApplicationsNotification"
api_version = "101051"
category = "Guilds"
+++

# ClearGuildHasNewApplicationsNotification

Clears the notification for new guild applications for a specified guild.

## Signature

```lua
ClearGuildHasNewApplicationsNotification(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild for which to clear the new applications notification. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 12345
ClearGuildHasNewApplicationsNotification(guildId)
