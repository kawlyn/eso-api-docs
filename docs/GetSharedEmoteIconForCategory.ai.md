+++
title = "GetSharedEmoteIconForCategory"
api_version = "101051"
category = "General"
+++

# GetSharedEmoteIconForCategory

Retrieves the shared icon texture path for a specific emote category.

## Signature

```lua
GetSharedEmoteIconForCategory(*[EmoteCategory|#EmoteCategory]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [EmoteCategory|#EmoteCategory] | The emote category to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| sharedEmoteIcon | textureName | The icon texture path for the category, or nil if no icon exists. |

## Example

```lua
local categories = PLAYER_EMOTE_MANAGER:GetEmoteCategories()

for _, category in ipairs(categories) do
    if category ~= EMOTE_CATEGORY_INVALID then
        local emoteIcon = PLAYER_EMOTE_MANAGER:GetSharedEmoteIconForCategory(category)
        local data = ZO_GamepadEntryData:New(GetString("SI_EMOTECATEGORY", category), emoteIcon)
        data:SetIconTintOnSelection(true)
        data.type = ACTION_TYPE_EMOTE
    end
end
