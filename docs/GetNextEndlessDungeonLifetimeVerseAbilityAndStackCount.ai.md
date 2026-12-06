+++
title = "GetNextEndlessDungeonLifetimeVerseAbilityAndStackCount"
api_version = "101051"
category = "General"
+++

# GetNextEndlessDungeonLifetimeVerseAbilityAndStackCount

Retrieves the next Endless Dungeon Verse ability and its stack count, starting from a specific ability ID.

## Signature

```lua
GetNextEndlessDungeonLifetimeVerseAbilityAndStackCount(*integer:nilable* _lastAbilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastAbilityId | integer:nilable | The ID of the last Verse ability retrieved. If nil, the function returns the first Verse. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextAbilityId | integer:nilable | The ID of the next Verse ability, or nil if there are no more Verses. |
| nextStackCount | integer:nilable | The current stack count of the Verse ability. |

## Example

```lua
local activeVerseAbilityId, numActiveVerseStacks = GetNextEndlessDungeonLifetimeVerseAbilityAndStackCount()
while activeVerseAbilityId do
    -- Process the Verse ability
    activeVerseAbilityId, numActiveVerseStacks = GetNextEndlessDungeonLifetimeVerseAbilityAndStackCount(activeVerseAbilityId)
end
