+++
title = "GetWorldEventInstanceUnitTag"
api_version = "101051"
category = "Group & Instance"
+++

# GetWorldEventInstanceUnitTag

Returns the unit tag for a specific unit within a world event instance.

## Signature

```lua
GetWorldEventInstanceUnitTag(*integer* _worldEventInstanceId_, *luaindex* _unitIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| worldEventInstanceId | integer | The ID of the world event instance. |
| unitIndex | luaindex | The index of the unit within the event instance. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the specified unit. |

## Example

```lua
local numUnits = GetNumWorldEventInstanceUnits(worldEventInstanceId)
for i = 1, numUnits do
    local unitTag = GetWorldEventInstanceUnitTag(worldEventInstanceId, i)
end
