+++
title = "GetGroupMaxSize"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupMaxSize

Returns the maximum number of players allowed in a group.

## Signature

```lua
GetGroupMaxSize()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| maxGroupSize | integer | The maximum number of players allowed in a group. |

## Example

```lua
local maxGroupSize = GetGroupMaxSize()
if groupSize < maxGroupSize then
    -- Logic to add player to group
end
