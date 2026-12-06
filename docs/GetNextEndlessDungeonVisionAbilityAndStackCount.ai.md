+++
title = "GetNextEndlessDungeonVisionAbilityAndStackCount"
api_version = "101051"
category = "General"
+++

# GetNextEndlessDungeonVisionAbilityAndStackCount

Returns the ID and stack count of the next vision ability in the endless dungeon.

## Signature

```lua
GetNextEndlessDungeonVisionAbilityAndStackCount(*integer:nilable* _lastAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastAbilityId | integer:nilable | The ID of the last vision ability to check for the next one. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextAbilityId | integer:nilable | The ID of the next vision ability, or nil if no more exist. |
| nextStackCount | integer:nilable | The stack count of the next vision ability. |

## Example

```lua
local activeVisionAbilityId, numActiveVisionStacks = GetNextEndlessDungeonVisionAbilityAndStackCount()
while activeVisionAbilityId do
    -- Process ability
    activeVisionAbilityId, numActiveVisionStacks = GetNextEndlessDungeonVisionAbilityAndStackCount(activeVisionAbilityId)
end
