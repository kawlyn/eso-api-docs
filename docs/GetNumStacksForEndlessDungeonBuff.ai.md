+++
title = "GetNumStacksForEndlessDungeonBuff"
api_version = "101051"
category = "General"
+++

# GetNumStacksForEndlessDungeonBuff

Returns the number of stacks for an Endless Dungeon buff.

## Signature

```lua
GetNumStacksForEndlessDungeonBuff(*integer* _buffAbilityId_, *bool* _includeLifetimeStacks_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| buffAbilityId | integer | The ID of the Endless Dungeon buff ability. |
| includeLifetimeStacks | bool | Whether to include lifetime stacks in the count. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stackCount | integer | The number of stacks currently active. |

## Example

```lua
local stackCount = GetNumStacksForEndlessDungeonBuff(buffAbilityId, includeLifetimeStacks)
