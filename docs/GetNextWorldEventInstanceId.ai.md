+++
title = "GetNextWorldEventInstanceId"
api_version = "101051"
category = "Group & Instance"
+++

# GetNextWorldEventInstanceId

Returns the next world event instance ID in the sequence starting from a given ID.

## Signature

```lua
GetNextWorldEventInstanceId(*integer:nilable* _lastWorldEventInstanceId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastWorldEventInstanceId | integer:nilable | The world event instance ID to find the next one after, or nil to start from the beginning. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextWorldEventInstanceId | integer:nilable | The next world event instance ID in the sequence, or nil if there are no more. |

## Example

```lua
local currentId = nil
while true do
    local nextId = GetNextWorldEventInstanceId(currentId)
    if nextId == nil then break end
    currentId = nextId
end
