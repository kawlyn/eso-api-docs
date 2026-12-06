+++
title = "GetEndlessDungeonGroupType"
api_version = "101051"
category = "Group & Instance"
+++

# GetEndlessDungeonGroupType

Returns the group type of the current endless dungeon instance.

## Signature

```lua
GetEndlessDungeonGroupType()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| endlessDungeonGroupType | EndlessDungeonGroupType | The group type of the current endless dungeon instance. |

## Example

```lua
local endlessDungeonGroupType = GetEndlessDungeonGroupType()
print(endlessDungeonGroupType)
