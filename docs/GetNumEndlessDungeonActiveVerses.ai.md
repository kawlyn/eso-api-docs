+++
title = "GetNumEndlessDungeonActiveVerses"
api_version = "101051"
category = "General"
+++

# GetNumEndlessDungeonActiveVerses

Returns the number of active verses currently active in the Endless Dungeon.

## Signature

```lua
GetNumEndlessDungeonActiveVerses()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActiveVerses | integer | The number of active verses currently active in the Endless Dungeon. |

## Example

```lua
local numActiveVerses = GetNumEndlessDungeonActiveVerses()
for activeVerseIndex = 1, numActiveVerses do
    local activeVerseAbilityId = GetEndlessDungeonActiveVerseAbility(activeVerseIndex)
end
