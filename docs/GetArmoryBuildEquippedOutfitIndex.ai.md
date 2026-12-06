+++
title = "GetArmoryBuildEquippedOutfitIndex"
api_version = "101051"
category = "General"
+++

# GetArmoryBuildEquippedOutfitIndex

Retrieves the index of the currently equipped outfit for a specific armory build.

## Signature

```lua
GetArmoryBuildEquippedOutfitIndex(luaindex buildIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buildIndex | luaindex | The index of the armory build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| outfitIndex | luaindex:nilable | The index of the equipped outfit, or nil if none is equipped. |

## Example

```lua
local equippedOutfitIndex = GetArmoryBuildEquippedOutfitIndex(buildIndex)
if equippedOutfitIndex then
    local outfitManipulator = ZO_OUTFIT_MANAGER:GetOutfitManipulator(GAMEPLAY_ACTOR_CATEGORY_PLAYER, equippedOutfitIndex)
    if outfitManipulator then
        return outfitManipulator:GetOutfitName()
    end
end
