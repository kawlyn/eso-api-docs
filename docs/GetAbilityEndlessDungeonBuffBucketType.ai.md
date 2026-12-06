+++
title = "GetAbilityEndlessDungeonBuffBucketType"
api_version = "101051"
category = "General"
+++

# GetAbilityEndlessDungeonBuffBucketType

Returns the bucket type for an endless dungeon buff ability.

## Signature

```lua
GetAbilityEndlessDungeonBuffBucketType(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| buffBucketType | [EndlessDungeonBuffBucketType] | The bucket type of the endless dungeon buff. |

## Example

```lua
local buffBucketType = GetAbilityEndlessDungeonBuffBucketType(buffAbilityId)
