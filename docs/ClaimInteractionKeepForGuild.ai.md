+++
title = "ClaimInteractionKeepForGuild"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# ClaimInteractionKeepForGuild

Claims an interaction keep for a specified guild.

## Signature

```lua
ClaimInteractionKeepForGuild(integer guildId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild for which to claim the keep. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 12345
ClaimInteractionKeepForGuild(guildId)
INTERACT_WINDOW:EndInteraction(GUILD_KEEP_CLAIM_INTERACTION)
