+++
title = "GetWeaponPairFromHotbarCategory"
api_version = "101051"
category = "General"
+++

# GetWeaponPairFromHotbarCategory

Returns the active weapon pair associated with a specific hotbar category.

## Signature

```lua
GetWeaponPairFromHotbarCategory(*[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The hotbar category to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| weaponPair | [ActiveWeaponPair|#ActiveWeaponPair] | The active weapon pair associated with the specified hotbar category. |

## Example

```lua
local hotbarCategory = ACTION_BAR_ASSIGNMENT_MANAGER:GetCurrentHotbarCategory()
local weaponPair = GetWeaponPairFromHotbarCategory(hotbarCategory)
