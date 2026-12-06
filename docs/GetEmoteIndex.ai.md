+++
title = "GetEmoteIndex"
api_version = "101051"
category = "General"
+++

# GetEmoteIndex

Returns the index of the specified emote ID.

## Signature

```lua
GetEmoteIndex(*integer* _emoteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| emoteId | integer | The ID of the emote to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| emoteIndex | luaindex:nilable | The index of the emote, or nil if the emote ID is invalid. |

## Example

```lua
local emoteId = 12345
local emoteIndex = GetEmoteIndex(emoteId)
if emoteIndex then
    local slashName, category, _, displayName = GetEmoteInfo(emoteIndex)
end
