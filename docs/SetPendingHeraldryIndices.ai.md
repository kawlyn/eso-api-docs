+++
title = "SetPendingHeraldryIndices"
api_version = "101051"
category = "General"
+++

# SetPendingHeraldryIndices

Sets the indices for the background and crest components of a guild's heraldry that are currently selected but not yet applied.

## Signature

```lua
SetPendingHeraldryIndices(*luaindex* _backgroundCategoryIndex_, *luaindex* _backgroundStyleIndex_, *luaindex* _backgroundPrimaryColorIndex_, *luaindex* _backgroundSecondaryColorIndex_, *luaindex* _crestCategoryIndex_, *luaindex* _crestStyleIndex_, *luaindex* _crestColorIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| backgroundCategoryIndex | luaindex | The category index for the background. |
| backgroundStyleIndex | luaindex | The style index for the background. |
| backgroundPrimaryColorIndex | luaindex | The primary color index for the background. |
| backgroundSecondaryColorIndex | luaindex | The secondary color index for the background. |
| crestCategoryIndex | luaindex | The category index for the crest. |
| crestStyleIndex | luaindex | The style index for the crest. |
| crestColorIndex | luaindex | The color index for the crest. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function ZO_GuildHeraldryManager_Shared:SetPendingIndices()
    SetPendingHeraldryIndices(
        self.selectedBackgroundCategory, self.selectedBackgroundStyle, self.selectedBackgroundPrimaryColor, self.selectedBackgroundSecondaryColor,
        self.selectedCrestCategory, self.selectedCrestStyle, self.selectedCrestColor
    )
end
