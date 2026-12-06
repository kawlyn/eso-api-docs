+++
title = "GetRepresentedGuildId"
api_version = "101051"
category = "Guilds"
+++

# GetRepresentedGuildId

Returns the ID of the guild the player is currently represented in.

## Signature

```lua
GetRepresentedGuildId()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild the player is currently represented in. |

## Example

```lua
local currentGuildId = GetRepresentedGuildId()
