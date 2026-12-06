+++
title = "IsInstanceEndlessDungeon"
api_version = "101051"
category = "Group & Instance"
+++

# IsInstanceEndlessDungeon

Checks whether the current game instance is an Endless Dungeon.

## Signature

```lua
IsInstanceEndlessDungeon()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isEndlessDungeon | bool | True if the current instance is an Endless Dungeon, otherwise false. |

## Example

```lua
local inEndlessDungeon = IsInstanceEndlessDungeon()
