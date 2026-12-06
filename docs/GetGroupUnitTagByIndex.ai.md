+++
title = "GetGroupUnitTagByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupUnitTagByIndex

Returns the unit tag string for a group member at the specified index.

## Signature

```lua
GetGroupUnitTagByIndex(luaindex sortIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| sortIndex | luaindex | The index of the group member. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string:nilable | The unit tag string for the member at the specified index, or nil if the index is invalid or the member is not in the group. |

## Example

```lua
for i = 1, GetGroupSize() do
    local unitTag = GetGroupUnitTagByIndex(i)
    if unitTag then
        -- Logic to handle the unit tag
    end
end
