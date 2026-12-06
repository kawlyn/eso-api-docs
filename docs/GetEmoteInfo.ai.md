+++
title = "GetEmoteInfo"
api_version = "101051"
category = "General"
+++

# GetEmoteInfo

Retrieves information about an emote, including its slash command, category, ID, display name, and gamepad UI visibility.

## Signature

```lua
GetEmoteInfo(luaindex emoteIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| emoteIndex | luaindex | The index of the emote to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| slashName | string | The slash command string used to trigger the emote. |
| category | [EmoteCategory|#EmoteCategory] | The category of the emote. |
| emoteId | integer | The unique ID of the emote. |
| displayName | string | The localized display name of the emote. |
| showInGamepadUI | bool | A boolean indicating if the emote is shown in the gamepad UI. |

## Example

```lua
local slashName, category, emoteId, displayName, showInGamepadUI = GetEmoteInfo(1)
if slashName ~= "" then
    print(displayName)
end
