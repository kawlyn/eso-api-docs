+++
title = "GetEffectiveAbilityIdForAbilityOnHotbarForArmoryBuild"
api_version = "101051"
category = "General"
+++

# GetEffectiveAbilityIdForAbilityOnHotbarForArmoryBuild

Returns the effective ability ID for a specific ability on a hotbar slot within an armory build, optionally filtering by category.

## Signature

```lua
GetEffectiveAbilityIdForAbilityOnHotbarForArmoryBuild(*integer* _abilityId_, *luaindex* _buildIndex_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to look up. |
| buildIndex | luaindex | The index of the armory build. |
| hotbarCategory | HotBarCategory: nilable | The category of the hotbar to check (optional). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| effectiveAbilityId | integer | The ID of the effective ability found, or nil if not found. |

## Example

No examples found in call sites.
