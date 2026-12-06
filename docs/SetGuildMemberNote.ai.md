+++
title = "SetGuildMemberNote"
api_version = "101051"
category = "Guilds"
+++

# SetGuildMemberNote

Sets the note text for a specific guild member.

## Signature

```lua
SetGuildMemberNote(integer guildId, luaindex memberIndex, string note)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| memberIndex | luaindex | The index of the guild member. |
| note | string | The note text to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 12345
local memberIndex = 1
local note = "This is a note"
SetGuildMemberNote(guildId, memberIndex, note)
