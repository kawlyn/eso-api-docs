+++
title = "IsEndlessDungeonStarted"
api_version = "101051"
category = "General"
+++

# IsEndlessDungeonStarted

Checks whether an Endless Dungeon is currently active.

## Signature

```lua
IsEndlessDungeonStarted()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEndlessDungeonStarted | bool | True if an Endless Dungeon is currently active, otherwise false. |

## Example

```lua
if ENDLESS_DUNGEON_MANAGER:IsEndlessDungeonStarted() then
    -- Logic to execute when an Endless Dungeon is active
end
