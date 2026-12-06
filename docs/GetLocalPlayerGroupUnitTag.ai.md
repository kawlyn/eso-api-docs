+++
title = "GetLocalPlayerGroupUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# GetLocalPlayerGroupUnitTag

Returns the unit tag of the local player in the group.

## Signature

```lua
GetLocalPlayerGroupUnitTag()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string:nilable | The unit tag of the local player in the group. |

## Example

```lua
local playerGroupTag = GetLocalPlayerGroupUnitTag()
local playerCompanionTag = GetCompanionUnitTagByGroupUnitTag(playerGroupTag)
