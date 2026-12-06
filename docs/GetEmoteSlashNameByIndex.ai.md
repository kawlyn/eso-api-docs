+++
title = "GetEmoteSlashNameByIndex"
api_version = "101051"
category = "Chat & Slash Commands"
+++

# GetEmoteSlashNameByIndex

Returns the slash command name for the emote at the specified index.

## Signature

```lua
GetEmoteSlashNameByIndex(*luaindex* _emoteIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| emoteIndex | luaindex | The index of the emote. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slashName | string | The slash command name for the emote. |

## Example

```lua
local slashName = GetEmoteSlashNameByIndex(1)
print(slashName)
