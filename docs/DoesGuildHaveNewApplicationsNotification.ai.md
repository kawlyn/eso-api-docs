+++
title = "DoesGuildHaveNewApplicationsNotification"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildHaveNewApplicationsNotification

Checks if a specific guild has new application notifications.

## Signature

```lua
DoesGuildHaveNewApplicationsNotification(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| doesHaveNotification | bool | True if the guild has new applications, otherwise false. |

## Example

```lua
local guildId = 1
if DoesGuildHaveNewApplicationsNotification(guildId) then
    print("This guild has new applications.")
end
