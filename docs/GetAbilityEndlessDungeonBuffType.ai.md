+++
title = "GetAbilityEndlessDungeonBuffType"
api_version = "101051"
category = "General"
+++

# GetAbilityEndlessDungeonBuffType

Returns the type of an Endless Dungeon buff and whether it is an Avatar Vision for a given ability ID.

## Signature

```lua
GetAbilityEndlessDungeonBuffType(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| buffType | [EndlessDungeonBuffType|#EndlessDungeonBuffType] | The type of the Endless Dungeon buff. |
| isAvatarVision | bool | Whether the buff is an Avatar Vision. |

## Example

```lua
local buffType, isAvatarVision = GetAbilityEndlessDungeonBuffType(abilityId)
