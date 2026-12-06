+++
title = "IsPlayerEmoteOverridden"
api_version = "101051"
category = "General"
+++

# IsPlayerEmoteOverridden

Checks if a specific player emote is overridden by a personality or similar system.

## Signature

```lua
IsPlayerEmoteOverridden(*integer* _emoteId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| emoteId | integer | The ID of the emote to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isOverridden | bool | True if the emote is overridden, false otherwise. |

## Example

```lua
local overriddenByPersonality = IsPlayerEmoteOverridden(emoteId)
if overriddenByPersonality then
    -- Handle the overridden emote
end
