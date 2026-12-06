+++
title = "SubmitGuildFinderApplication"
api_version = "101051"
category = "Guilds"
+++

# SubmitGuildFinderApplication

Submits an application to a guild found in the Guild Finder with a specific message.

## Signature

```lua
SubmitGuildFinderApplication(*integer* _guildId_, *string* _applicationMessage_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to apply to. |
| applicationMessage | string | The message to include with the application. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| applicationResult | [GuildApplicationResponse|#GuildApplicationResponse] | The result of the application submission. |

## Example

```lua
local result = SubmitGuildFinderApplication(12345, "Hello, I would like to join.")
