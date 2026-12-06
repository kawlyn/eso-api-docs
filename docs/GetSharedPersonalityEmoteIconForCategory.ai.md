+++
title = "GetSharedPersonalityEmoteIconForCategory"
api_version = "101051"
category = "General"
+++

# GetSharedPersonalityEmoteIconForCategory

Retrieves the texture path for a shared personality emote icon based on the specified category.

## Signature

```lua
GetSharedPersonalityEmoteIconForCategory([EmoteCategory|#EmoteCategory] category)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [EmoteCategory|#EmoteCategory] | The emote category to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sharedPersonalityEmoteIcon | textureName | The texture name of the shared personality emote icon. |

## Example

```lua
local icon = PLAYER_EMOTE_MANAGER:GetSharedPersonalityEmoteIconForCategory(EMOTE_CATEGORY_DANCE)
